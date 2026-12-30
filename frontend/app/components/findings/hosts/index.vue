<template>
  <div>
    <FindingsMultiple
      endpoint="/api/hosts/"
      entity-name="Host"
      entity-name-plural="Hosts"
      icon="i-lucide-server"
      :columns="columns"
      :filters="[
        {
          key: 'os_type',
          label: 'OS',
          icon: 'i-lucide-monitor',
          type: 'select',
          options: hostOS,
          labelKey: 'value',
        },
      ]"
      :ordering="[
        'id',
        'ip',
        'domain',
        { id: 'os_type', label: 'OS' },
        'country',
        'city',
      ]"
      :visibility="{ whois: false, ports: false }"
      is-asset
      has-hacktricks
      :disable-url-sync="disableUrlSync"
      :link-to-original-page="linkToOriginalPage"
    />
    <LazyUModal
      v-if="selectedHost"
      v-model:open="locationModalOpen"
      title="Geolocation"
      :description="
        selectedHost.city ? selectedHost.city : selectedHost.country
      "
      :ui="{ content: 'sm:max-w-3xl sm:max-h-xl' }"
    >
      <template v-if="selectedHost.country && selectedHost.city" #description>
        <div class="flex items-center gap-2">
          <UIcon :name="`cif:${selectedHost.country.toLowerCase()}`" />
          <span class="text-base">{{ selectedHost.city }}</span>
        </div>
      </template>
      <template #body>
        <FindingsHostsLocations :hosts="[selectedHost]" />
      </template>
    </LazyUModal>
    <LazyUModal
      v-if="selectedHost"
      v-model:open="malwareModalOpen"
      title="Malware Analysis"
      :ui="{ content: 'sm:max-w-3xl sm:max-h-xl' }"
    >
      <template #body>
        <FindingsHostsMalware :host="selectedHost" />
      </template>
    </LazyUModal>
  </div>
</template>

<script setup lang="ts">
import { hostOS, malwareAnalysisVerdicts } from "~/constants";
import { useIntegrationsStore } from "~/store/integrations";
import type { Host } from "~/types/models";

defineProps<{ disableUrlSync?: boolean; linkToOriginalPage?: string }>();
const route = useRoute();
const table = useTable();
const integrations = useIntegrationsStore();
const { getSources } = useMalwareAnalysis();
const locationModalOpen = ref(false);
const malwareModalOpen = ref(false);
const selectedHost = ref();

function getMalwareAnalysis(host: Host) {
  const sources = getSources(host).map((s) => s.slot);
  const total = host.total_analysis ?? 0;
  const verdict = sources.includes("scanmalware")
    ? malwareAnalysisVerdicts.find(
        (v) => v.value === host.malware_analysis_verdict,
      )
    : undefined;
  const hasEngines = sources.includes("virustotal") && total > 0;
  if (verdict && (verdict.value !== "NOT_ASSESSED" || !hasEngines)) {
    return { label: verdict.label, icon: verdict.icon, color: verdict.color };
  }
  if (!hasEngines) return undefined;
  const percentage =
    (Math.max(
      0,
      total - (host.malicious_analysis ?? 0) - (host.suspicious_analysis ?? 0),
    ) *
      100) /
    total;
  return {
    label: `${percentage.toPrecision(3)}% Legitimate`,
    color: percentage > 50 ? "success" : percentage < 20 ? "error" : "warning",
  };
}

const columns = computed(() => [
  {
    accessorKey: "ip",
    header: "IP",
    icon: "i-lucide-server",
    cell: ({ row }) => table.valueCell(row.getValue("ip")),
  },
  {
    accessorKey: "domain",
    header: "Domain",
    icon: "i-lucide-globe",
    cell: ({ row }) => table.valueCell(row.getValue("domain")),
  },
  {
    accessorKey: "os",
    header: "OS",
    icon: "i-lucide-monitor",
    cell: ({ row }) => {
      const osConfig = hostOS.find((o) => o.value === row.original.os_type);
      return table.iconAndValueCell(
        osConfig?.icon,
        row.original.os,
        osConfig?.color,
      );
    },
  },
  {
    accessorKey: "country",
    header: "Country",
    icon: "i-lucide-earth",
    cell: ({ row }) =>
      row.original.country
        ? row.original.latitude && row.original.longitude
          ? h(resolveComponent("UButton"), {
              label: row.original.country,
              icon: `cif:${row.original.country.toLowerCase()}`,
              color: "neutral",
              variant: "ghost",
              onClick: () => {
                selectedHost.value = row.original;
                locationModalOpen.value = true;
              },
            })
          : table.iconAndValueCell(
              `cif:${row.original.country.toLowerCase()}`,
              row.original.country,
            )
        : table.noDataCell,
  },
  {
    accessorKey: "city",
    header: "City",
    icon: "i-lucide-map-pin",
    cell: ({ row }) => {
      return row.original.latitude && row.original.longitude
        ? h(resolveComponent("UButton"), {
            label: row.original.city,
            color: "neutral",
            variant: "ghost",
            onClick: () => {
              selectedHost.value = row.original;
              locationModalOpen.value = true;
            },
          })
        : table.valueCell(row.original.city);
    },
  },
  ...(integrations.virustotal.integration?.enabled ||
  integrations.scanmalware?.enabled
    ? [
        {
          accessorKey: "malware_analysis_verdict",
          header: "Malware Analysis",
          icon: "i-lucide-search-code",
          cell: ({ row }) => {
            const analysis = getMalwareAnalysis(row.original);
            return analysis
              ? h(resolveComponent("UButton"), {
                  ...analysis,
                  variant: "subtle",
                  onClick: () => {
                    selectedHost.value = row.original;
                    malwareModalOpen.value = true;
                  },
                })
              : table.noDataCell;
          },
        },
      ]
    : []),
  ...(integrations.virustotal.integration?.enabled
    ? [
        {
          accessorKey: "reputation",
          header: "Reputation",
          icon: "i-lucide-badge-check",
          cell: ({ row }) => {
            const rep = row.original.reputation || 0;
            return table.iconAndValueCell(
              rep > 0
                ? "i-lucide-badge-check"
                : rep < 0
                  ? "i-lucide-badge-alert"
                  : "i-lucide-badge-question-mark",
              formatCount(rep),
              rep > 0 ? "success" : rep < 0 ? "error" : "neutral",
            );
          },
        },
        {
          accessorKey: "whois",
          header: "Whois",
          icon: "i-lucide-database-search",
          cell: ({ row }) =>
            row.original.whois
              ? h(
                  resolveComponent("UPopover"),
                  {},
                  {
                    default: () =>
                      h(resolveComponent("UButton"), {
                        icon: "i-lucide-info",
                        label: "WHOIS",
                        variant: "ghost",
                        color: "neutral",
                        size: "xs",
                      }),
                    content: () =>
                      h(
                        "pre",
                        {
                          class:
                            "text-xs p-3 max-h-64 overflow-y-auto whitespace-pre-wrap max-w-xs font-mono",
                        },
                        row.original.whois,
                      ),
                  },
                )
              : table.noDataCell,
        },
      ]
    : []),
  {
    accessorKey: "ports",
    header: "Ports",
    icon: "i-lucide-ethernet-port",
    cell: ({ row }) => {
      const basePath = `/ports?host=${row.original.id}`;
      return table.counterCell(
        row.original?.port?.length,
        route.params.project_id
          ? `/projects/${route.params.project_id}${basePath}`
          : basePath,
      );
    },
  },
]);

onMounted(() => {
  integrations.fetchVirusTotal();
  integrations.fetchScanMalware();
});
</script>
