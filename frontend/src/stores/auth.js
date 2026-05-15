import { defineStore } from "pinia";

const STORAGE_KEY = "proxyhub_token";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    token: localStorage.getItem(STORAGE_KEY),
  }),
  actions: {
    setToken(token) {
      this.token = token;
      if (token) {
        localStorage.setItem(STORAGE_KEY, token);
      } else {
        localStorage.removeItem(STORAGE_KEY);
      }
    },
    logout() {
      this.setToken(null);
    },
  },
});
