<template>
  <v-app>
    <v-app-bar flat density="comfortable" color="surface">
      <v-toolbar-title class="text-primary font-weight-bold">ProxyHub</v-toolbar-title>
      <v-spacer />
      <v-btn v-if="auth.token" variant="text" to="/profile">Личный кабинет</v-btn>
      <v-btn v-if="!auth.token" variant="text" to="/login">Вход</v-btn>
      <v-btn v-if="!auth.token" variant="text" to="/register">Регистрация</v-btn>
      <v-btn v-if="auth.token" variant="text" color="error" @click="logout">Выход</v-btn>
    </v-app-bar>
    <v-main class="bg-surface">
      <router-view />
    </v-main>
  </v-app>
</template>

<script setup>
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();
const auth = useAuthStore();

function logout() {
  auth.logout();
  router.push("/login");
}
</script>
