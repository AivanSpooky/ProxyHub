<template>
  <v-container class="py-10" style="max-width: 480px">
    <v-card elevation="4" rounded="lg">
      <v-card-title class="text-h5">Регистрация</v-card-title>
      <v-card-text>
        <v-form @submit.prevent="submit">
          <v-text-field v-model="email" label="Email" type="email" autocomplete="email" required />
          <v-text-field
            v-model="password"
            label="Пароль"
            type="password"
            autocomplete="new-password"
            required
          />
          <v-text-field
            v-model="passwordConfirm"
            label="Подтверждение пароля"
            type="password"
            autocomplete="new-password"
            required
          />
          <v-alert v-if="error" type="error" variant="tonal" class="mb-4">{{ error }}</v-alert>
          <v-btn type="submit" color="primary" block :loading="loading">Зарегистрироваться</v-btn>
        </v-form>
      </v-card-text>
    </v-card>
    <v-snackbar v-model="snackbar" color="success" timeout="4000">
      Письмо с ключом отправлено на почту
    </v-snackbar>
  </v-container>
</template>

<script setup>
import { ref } from "vue";
import { http } from "@/api/http";
import { formatApiError } from "@/api/errors";

const email = ref("");
const password = ref("");
const passwordConfirm = ref("");
const loading = ref(false);
const error = ref("");
const snackbar = ref(false);

async function submit() {
  error.value = "";
  loading.value = true;
  try {
    await http.post("/api/auth/register", {
      email: email.value,
      password: password.value,
      password_confirm: passwordConfirm.value,
    });
    snackbar.value = true;
  } catch (e) {
    error.value = formatApiError(e, "Не удалось зарегистрироваться");
  } finally {
    loading.value = false;
  }
}
</script>
