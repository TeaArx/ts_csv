<template>
  <Form
    :initial-values="initialValues"
    @submit="handleSubmit"
    class="max-w-xl mx-auto space-y-6 bg-white p-6 rounded shadow"
  >
    <div>
      <label class="block mb-1 font-semibold" for="last_name">Фамилия*</label>
      <Field
        id="last_name"
        name="last_name"
        :rules="{ required: true, max: 100 }"
        v-slot="{ field, meta }"
      >
        <input
          v-bind="field"
          type="text"
          class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          :class="{ 'border-red-500': meta.touched && meta.valid }"
          placeholder="Введите фамилию"
          autocomplete="family-name"
        />
      </Field>
      <ErrorMessage name="last_name" class="text-red-600 text-sm mt-1" />
    </div>

    <div>
      <label class="block mb-1 font-semibold" for="first_name">Имя*</label>
      <Field
        id="first_name"
        name="first_name"
        :rules="{ required: true, max: 100 }"
        v-slot="{ field, meta }"
      >
        <input
          v-bind="field"
          type="text"
          class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          :class="{ 'border-red-500': meta.touched && meta.valid }"
          placeholder="Введите имя"
          autocomplete="given-name"
        />
      </Field>
      <ErrorMessage name="first_name" class="text-red-600 text-sm mt-1" />
    </div>

    <div>
      <label class="block mb-1 font-semibold" for="phone">Телефон*</label>
      <Field
        id="phone"
        name="phone"
        :rules="{ required: true, phoneFormat: true }"
        v-slot="{ field, meta }"
      >
        <input
          v-bind="field"
          type="tel"
          placeholder="+79999999999"
          class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          :class="{ 'border-red-500': meta.touched && meta.valid }"
          autocomplete="tel"
        />
      </Field>
      <ErrorMessage name="phone" class="text-red-600 text-sm mt-1" />
    </div>

    <div>
      <label class="block mb-1 font-semibold" for="email">Email</label>
      <Field
        id="email"
        name="email"
        :rules="{ email: true }"
        v-slot="{ field, meta }"
      >
        <input
          v-bind="field"
          type="email"
          placeholder="example@mail.com"
          class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          :class="{ 'border-red-500': meta.touched && meta.valid }"
          autocomplete="email"
        />
      </Field>
      <ErrorMessage name="email" class="text-red-600 text-sm mt-1" />
    </div>

    <div>
      <label class="block mb-1 font-semibold" for="comment">Комментарий</label>
      <Field
        id="comment"
        name="comment"
        :rules="{ max: 1000 }"
        v-slot="{ field, meta }"
      >
        <textarea
          v-bind="field"
          rows="4"
          class="w-full px-3 py-2 border rounded-md resize-none focus:outline-none focus:ring-2 focus:ring-blue-500"
          :class="{ 'border-red-500': meta.touched && meta.valid }"
          placeholder="Ваш комментарий"
        />
      </Field>
      <ErrorMessage name="comment" class="text-red-600 text-sm mt-1" />
    </div>

    <div
      v-if="message"
      class="text-center font-semibold"
      :class="message.type === 'error' ? 'text-red-600' : 'text-green-600'"
    >
      {{ message.text }}
    </div>

    <button
      v-else
      type="submit"
      class="w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700 transition"
    >
      Отправить
    </button>
  </Form>
</template>

<script setup lang="ts">
import { ref } from "vue";
import { Form, Field, ErrorMessage, defineRule, configure } from "vee-validate";
import { required, max, email as emailRule } from "@vee-validate/rules";
import { OrderService, type OrderPayload } from "@/api/OrderService";

defineRule("required", required);
defineRule("max", max);
defineRule("email", emailRule);
defineRule("phoneFormat", (value: string) => {
  if (!value) return false;
  return /^\+7\d{10}$/.test(value);
});

configure({
  generateMessage: (ctx) => {
    switch (ctx.rule?.name) {
      case "required":
        if (ctx.field === "last_name")
          return "Фамилия обязательна для заполнения";
        if (ctx.field === "first_name") return "Имя обязательно для заполнения";
        if (ctx.field === "phone") return "Телефон обязателен для заполнения";
        return `Поле ${ctx.field} обязательно`;
      case "max":
        if (ctx.field === "last_name")
          return "Фамилия слишком длинная (макс. 100 символов)";
        if (ctx.field === "first_name")
          return "Имя слишком длинное (макс. 100 символов)";
        if (ctx.field === "comment")
          return "Комментарий слишком длинный (макс. 1000 символов)";
        return `Поле ${ctx.field} слишком длинное`;
      case "email":
        return "Некорректный email";
      case "phoneFormat":
        return "Телефон должен быть в формате +79999999999";
      default:
        return `Поле ${ctx.field} невалидно`;
    }
  },
});

const initialValues = ref<OrderPayload>({
  last_name: "",
  first_name: "",
  phone: "",
  email: "",
  comment: "",
});

const message = ref<{ type: "success" | "error"; text: string } | null>(null);

const handleSubmit = async (values: Record<string, any>) => {
  message.value = null;

  const typedValues: OrderPayload = {
    last_name: values.last_name,
    first_name: values.first_name,
    phone: values.phone,
    email: values.email || undefined,
    comment: values.comment || undefined,
  };

  try {
    await OrderService.submit(typedValues);
    message.value = { type: "success", text: "Отправлено" };
    Object.assign(initialValues.value, {
      last_name: "",
      first_name: "",
      phone: "",
      email: "",
      comment: "",
    });
    setTimeout(() => (message.value = null), 3000);
  } catch (error: any) {
    if (error.response?.status === 400) {
      message.value = {
        type: "error",
        text: `Ошибка валидации: ${JSON.stringify(error.response.data)}`,
      };
    } else {
      message.value = { type: "error", text: "Ошибка отправки" };
    }
    setTimeout(() => (message.value = null), 5000);
  }
};
</script>
