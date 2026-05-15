<template>
  <v-container class="py-10" style="max-width: 480px">
    <v-card elevation="4" rounded="lg">
      <v-card-title class="text-h5">Вход</v-card-title>
      <v-card-text>
        <v-form @submit.prevent="submit">
          <v-text-field v-model="email" label="Email" type="email" autocomplete="username" required />
          <v-text-field
            v-model="password"
            label="Пароль"
            type="password"
            autocomplete="current-password"
            required
          />
          <v-alert v-if="error" type="error" variant="tonal" class="mb-4">{{ error }}</v-alert>
          <v-btn type="submit" color="primary" block :loading="loading">Войти</v-btn>
        </v-form>
      </v-card-text>
    </v-card>
  </v-container>
</template>

<script setup>
import { ref } from "vue";
import { useRoute, useRouter } from "vue-router";
import { http } from "@/api/http";
import { formatApiError } from "@/api/errors";
import { useAuthStore } from "@/stores/auth";

const route = useRoute();
const router = useRouter();
const auth = useAuthStore();

const email = ref("");
const password = ref("");
const loading = ref(false);
const error = ref("");

async function submit() {
  error.value = "";
  loading.value = true;
  try {
    const { data } = await http.post("/api/auth/login", {
      email: email.value,
      password: password.value,
    });
    auth.setToken(data.access_token);
    const redirect = route.query.redirect ?? "/profile";
    router.push(typeof redirect === "string" ? redirect : "/profile");
  } catch (e) {
    error.value = formatApiError(e, "Ошибка входа");
  } finally {
    loading.value = false;
  }
}
</script>
