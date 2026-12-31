<template>
  <div class="flex flex-wrap items-center gap-8 w-full">
    <UCard
      v-if="host.reputation"
      :class="
        host.reputation > 0
          ? 'bg-success/10 ring-success/30'
          : 'bg-error/10 ring-error/30'
      "
      class="flex-1 min-w-48 text-center"
    >
      <p
        :class="host.reputation > 0 ? 'text-success' : 'text-error'"
        class="text-6xl font-bold tabular-nums"
      >
        {{ host.reputation > 0 ? "+" : "" }}{{ host.reputation }}
      </p>
      <p class="text-muted mt-2">Reputation Score</p>
    </UCard>
    <MetricsChartsHalfDonut
      v-if="(host.total_analysis ?? 0) > 0"
      :data="data"
      :central-label="`${percentage?.toPrecision(3)}% Legitimate`"
      :radius="150"
      :tooltip="
        (d) => `<b>${d.value} ${d.data.label}</b><br>${d.data.description}`
      "
      class="flex-2 min-w-80"
    />
  </div>
</template>

<script setup lang="ts">
import type { Host } from "~/types/models";

const props = defineProps<{ host: Host }>();

const legitimate = computed(() =>
  Math.max(
    0,
    (props.host.total_analysis ?? 0) -
      (props.host.malicious_analysis ?? 0) -
      (props.host.suspicious_analysis ?? 0),
  ),
);
const data = computed(() => [
  {
    label: "Malicious",
    description: "Engines that flagged this host as a threat",
    value: props.host.malicious_analysis ?? 0,
    color: "var(--color-error-500)",
  },
  {
    label: "Suspicious",
    description: "Engines that consider this host potentially harmful",
    value: props.host.suspicious_analysis ?? 0,
    color: "var(--color-warning-500)",
  },
  {
    label: "Legitimate",
    description: "Engines that found no issues with this host",
    value: legitimate.value,
    color: "var(--color-success-500)",
  },
]);
const percentage = computed(() =>
  (props.host.total_analysis ?? 0) > 0
    ? (legitimate.value * 100) / props.host.total_analysis
    : undefined,
);
</script>
