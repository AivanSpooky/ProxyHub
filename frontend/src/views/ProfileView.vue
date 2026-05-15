<template>
  <v-container class="py-10" style="max-width: 640px">
    <v-card elevation="4" rounded="lg">
      <v-card-title class="text-h5">Личный кабинет</v-card-title>
      <v-card-text>
        <div v-if="loading" class="text-center py-6">
          <v-progress-circular indeterminate color="primary" />
        </div>
        <template v-else-if="profile">
          <div class="mb-4">
            <div class="text-caption text-medium-emphasis">Email</div>
            <div class="text-body-1">{{ profile.email }}</div>
          </div>
          <div class="mb-4">
            <div class="text-caption text-medium-emphasis">Текущий ключ активации</div>
            <v-chip v-if="profile.activation_key" color="secondary" class="mt-1 font-monospace">
              {{ profile.activation_key }}
            </v-chip>
            <div v-else class="text-body-2 mt-1 text-medium-emphasis">
              Нет активного ключа (использован или не выпускался). Нажмите «Обновить ключ».
            </div>
          </div>
          <div class="d-flex flex-wrap ga-2 mb-6">
            <v-btn color="primary" :loading="rotating" @click="rotateKey">Обновить ключ</v-btn>
            <v-btn variant="tonal" @click="pwdDialog = true">Сменить пароль</v-btn>
          </div>
          <v-alert v-if="msg" type="success" variant="tonal" density="compact">{{ msg }}</v-alert>
          <v-alert v-if="err" type="error" variant="tonal" density="compact">{{ err }}</v-alert>
        </template>
      </v-card-text>
    </v-card>

    <v-dialog v-model="pwdDialog" max-width="420">
      <v-card>
        <v-card-title>Смена пароля</v-card-title>
        <v-card-text>
          <v-text-field v-model="oldPwd" label="Текущий пароль" type="password" />
          <v-text-field v-model="newPwd" label="Новый пароль" type="password" />
          <v-alert v-if="pwdErr" type="error" variant="tonal">{{ pwdErr }}</v-alert>
        </v-card-text>
        <v-card-actions>
          <v-spacer />
          <v-btn variant="text" @click="pwdDialog = false">Отмена</v-btn>
          <v-btn color="primary" :loading="pwdLoading" @click="changePassword">Сохранить</v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-container>
</template>

<script setup>
import { onMounted, ref } from "vue";
import { http } from "@/api/http";
import { formatApiError } from "@/api/errors";

const loading = ref(true);
const profile = ref(null);
const rotating = ref(false);
const msg = ref("");
const err = ref("");
const pwdDialog = ref(false);
const oldPwd = ref("");
const newPwd = ref("");
const pwdLoading = ref(false);
const pwdErr = ref("");

async function load() {
  loading.value = true;
  err.value = "";
  try {
    const { data } = await http.get("/api/users/me");
    profile.value = data;
  } catch (e) {
    err.value = formatApiError(e, "Не удалось загрузить профиль");
  } finally {
    loading.value = false;
  }
}

async function rotateKey() {
  msg.value = "";
  err.value = "";
  rotating.value = true;
  try {
    const { data } = await http.post("/api/users/me/rotate-key");
    msg.value = data.message;
    await load();
  } catch (e) {
    err.value = formatApiError(e, "Ошибка обновления ключа");
  } finally {
    rotating.value = false;
  }
}

async function changePassword() {
  pwdErr.value = "";
  pwdLoading.value = true;
  try {
    await http.post("/api/users/me/change-password", {
      old_password: oldPwd.value,
      new_password: newPwd.value,
    });
    pwdDialog.value = false;
    oldPwd.value = "";
    newPwd.value = "";
    msg.value = "Пароль обновлён";
  } catch (e) {
    pwdErr.value = formatApiError(e, "Не удалось сменить пароль");
  } finally {
    pwdLoading.value = false;
  }
}

onMounted(load);
</script>
