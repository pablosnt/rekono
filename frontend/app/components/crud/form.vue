<template>
  <UForm
    ref="form"
    :state="formData"
    :validate-on="['input', 'change']"
    :schema="formSchema"
    :loading="loading"
    class="mx-auto"
    @submit="save()"
  >
    <div :class="['grid gap-4', gridCols]">
      <template v-for="field in formFields" :key="field.key">
        <UFormField
          v-if="!field.hidden"
          :name="field.key"
          :label="field.type !== 'checkbox' ? field.label : undefined"
          :aria-label="field.label"
          :required="field.required"
          :hint="field.hint"
          :help="field.help"
        >
          <UInput
            v-if="field.type === 'text' || field.type === 'password'"
            v-model="formData[field.key] as string"
            class="w-full"
            :placeholder="field.placeholder"
            :icon="field.icon"
            :required="field.required"
            :type="
              field.type === 'text' || showPassword[field.key]
                ? 'text'
                : 'password'
            "
            :size="field.size || 'lg'"
            :disabled="field.disabled === true"
            :inputmode="field.inputMode"
          >
            <template
              v-if="
                field.type === 'password' &&
                !isMaskedSecret(formData[field.key])
              "
              #trailing
            >
              <UButton
                color="neutral"
                variant="link"
                size="sm"
                :icon="
                  showPassword[field.key] ? 'i-lucide-eye-off' : 'i-lucide-eye'
                "
                :aria-label="
                  showPassword[field.key] ? 'Hide password' : 'Show password'
                "
                :aria-pressed="showPassword[field.key]"
                @click="
                  showPassword[field.key] =
                    showPassword[field.key] !== undefined
                      ? !showPassword[field.key]
                      : true
                "
              />
            </template>
          </UInput>
          <UInputNumber
            v-if="field.type === 'number'"
            v-model="formData[field.key] as number"
            class="w-full"
            :placeholder="field.placeholder"
            :min="field.min"
            :max="field.max"
            :step="field.step"
            :format-options="{ useGrouping: false }"
            :required="field.required"
            :size="field.size || 'lg'"
            :disabled="field.disabled === true"
          />
          <UTextarea
            v-else-if="field.type === 'textarea'"
            v-model="formData[field.key] as any"
            class="w-full"
            :placeholder="field.placeholder"
            :required="field.required"
            :rows="5"
            :disabled="field.disabled === true"
          />
          <USelectMenu
            v-else-if="field.type === 'select' || field.type === 'multiselect'"
            v-model="formData[field.key] as any"
            class="w-full"
            :placeholder="field.placeholder"
            :items="field.options"
            :value-key="field.valueKey || 'value'"
            :label-key="field.labelKey || 'label'"
            :required="field.required"
            :multiple="field.type === 'multiselect'"
            :avatar="
              (Array.isArray(field.options)
                ? field.options.find(
                    (option: FilterOption) =>
                      option.value === formData[field.key],
                  )?.avatar
                : undefined) || field.avatar
            "
            :icon="
              (Array.isArray(field.options)
                ? field.options.find(
                    (option: FilterOption) =>
                      option.value === formData[field.key],
                  )?.icon
                : undefined) || field.icon
            "
            :size="field.size || 'lg'"
            leading
            :disabled="field.disabled === true"
            :aria-label="field.label"
          >
            <template v-if="field.clearable" #trailing>
              <UIcon
                v-if="
                  formData[field.key] === null ||
                  formData[field.key] === undefined
                "
                class="group-data-[state=open]:rotate-180 transition-transform duration-200"
                name="i-lucide-chevron-down"
              />
              <UButton
                v-else
                icon="i-lucide-x"
                variant="ghost"
                color="neutral"
                size="sm"
                :aria-label="`Clear ${field.label}`"
                @click="formData[field.key] = null"
              />
            </template>
          </USelectMenu>
          <UCheckbox
            v-else-if="field.type === 'checkbox'"
            v-model="formData[field.key]"
            :label="field.label"
            :aria-label="field.label"
            :disabled="field.disabled === true"
          />
          <TagsForm
            v-else-if="field.type === 'tags'"
            v-model="formData[field.key]"
            :placeholder="field.placeholder"
            :icon="field.icon"
            :size="field.size"
            :disabled="field.disabled === true"
          />
          <UFileUpload
            v-else-if="field.type === 'file'"
            v-model="formData[field.key]"
            :accept="field.accept"
            :label="field.fileUploadLabel"
            :description="field.fileUploadDescription"
            :required="field.required"
            :file-icon="field.icon"
            color="neutral"
            :size="field.size || 'xl'"
            highlight
            :disabled="field.disabled === true"
          />
          <UInputDate
            v-else-if="field.type === 'date'"
            v-model="formData[field.key]"
            class="w-full"
            :min-value="field.minValue || today(getLocalTimeZone())"
            :size="field.size || 'lg'"
            variant="outline"
            :hour-cycle="24"
          >
            <template #leading>
              <UPopover>
                <UButton
                  color="neutral"
                  variant="link"
                  icon="i-lucide-calendar"
                  aria-label="Select a date"
                  class="px-0"
                />
                <template #content>
                  <UCalendar
                    v-model="formData[field.key]"
                    :min-value="field.minValue || today(getLocalTimeZone())"
                    :default-placeholder="field.initialCalendarDate as any"
                    class="p-2"
                  />
                </template>
              </UPopover>
            </template>
            <template v-if="formData[field.key]" #trailing>
              <UButton
                color="neutral"
                variant="link"
                icon="i-lucide-x"
                aria-label="Clear selected date"
                @click="delete formData[field.key]"
              />
            </template>
          </UInputDate>
        </UFormField>
      </template>
    </div>
  </UForm>
</template>

<script setup lang="ts">
import type { FilterOption, CrudConfig } from "~/types/crud";
import { today, getLocalTimeZone } from "@internationalized/date";

const props = withDefaults(
  defineProps<{
    api: typeof useApi;
    config: CrudConfig;
    entity?: Record<string, unknown>;
    gridCols?: string;
  }>(),
  {
    gridCols: "grid-cols-1",
  },
);
const emit = defineEmits<{
  submit: [data: Record<string, unknown>];
  "validation-change": [isValid: boolean];
  "new-loading": [newLoading: boolean];
  error: [error: object];
}>();

const loading = ref(false);
const showPassword = ref({});
const form = ref();
const isFileUpload = ref(false);
const formFields = computed(() => {
  if (props.entity && props.config.editFormFields) {
    return props.config.editFormFields;
  }
  if (!props.entity && props.config.createFormFields) {
    return props.config.createFormFields;
  }
  return props.config.formFields || [];
});
const formSchema = computed(() => {
  if (props.entity && props.config.editFormSchema) {
    return toRaw(props.config.editFormSchema);
  }
  if (!props.entity && props.config.createFormSchema) {
    return toRaw(props.config.createFormSchema);
  }
  return toRaw(props.config.formSchema);
});
const formData = ref<Record<string, unknown>>({});

watch(
  [formFields, () => props.entity],
  () => {
    formData.value = initFormData();
  },
  { immediate: true },
);
watch(formData, (data) => validate(data), { deep: true, immediate: true });

function initFormData() {
  const data: Record<string, unknown> = {};
  for (const field of formFields.value) {
    if (field.type === "tags") {
      data[field.key] =
        props.entity && Array.isArray(props.entity[field.key])
          ? [...props.entity[field.key]]
          : [];
    } else if (field.type === "file") {
      data[field.key] = null;
      isFileUpload.value = true;
    } else if (props.entity) {
      data[field.key] = props.entity[field.key] ?? "";
    }
  }
  return data;
}

function validate(data) {
  if (formSchema.value) {
    try {
      formSchema.value?.parse(data);
      emit("validation-change", true);
    } catch {
      emit("validation-change", false);
    }
  }
}

function isMaskedSecret(value: string | undefined) {
  return Boolean(value) && /^\*+$/u.test(value);
}

function body() {
  if (isFileUpload.value) {
    const formBody = new FormData();
    for (const field of Object.keys(props.config.defaultBody || {})) {
      formBody.append(field, props.config.defaultBody[field]);
    }
    for (const field of formFields.value) {
      if (field.key === "confirmpassword") continue;
      if (field.key in formData.value) {
        if (
          field.type === "password" &&
          typeof formData.value[field.key] === "string"
        ) {
          if (isMaskedSecret(formData.value[field.key])) {
            continue;
          }
        } else if (field.type === "date" && data[field.key]) {
          formBody.append(field.key, formData.value[field.key].toString());
        } else {
          formBody.append(field.key, formData.value[field.key]);
        }
      }
    }
    return formBody;
  }
  const data = { ...formData.value, ...props.config.defaultBody };
  for (const field of formFields.value) {
    if (field.type === "date" && data[field.key]) {
      data[field.key] = data[field.key].toString();
    } else if (
      field.type === "password" &&
      typeof data[field.key] === "string" &&
      (field.key === "confirmpassword" || isMaskedSecret(data[field.key]))
    ) {
      delete data[field.key];
    }
  }
  return data;
}

function save() {
  loading.value = true;
  emit("new-loading", true);
  const data = body();
  const entityName = props.config.entityName
    ? firstUpper(props.config.entityName)
    : props.config.entityName;
  const request = props.entity
    ? props.config.putEndpoint
      ? useApi("", true).update(
          props.config.putEndpoint(props.entity),
          data,
          {},
          entityName,
        )
      : props.api.update(
          props.entity.id ? `${props.entity.id}/` : "",
          data,
          {},
          entityName,
        )
    : props.api.create("", data, {}, entityName, null, props.config.createVerb);
  request
    .then((response) => {
      emit("submit", response);
    })
    .catch((error) => {
      emit("error", error);
    })
    .finally(() => {
      loading.value = false;
      emit("new-loading", false);
    });
}

function submit() {
  form.value.submit();
}

defineExpose({ submit, formData });
</script>
