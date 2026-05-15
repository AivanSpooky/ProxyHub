import "vuetify/styles";
import { createVuetify } from "vuetify";

export default createVuetify({
  theme: {
    defaultTheme: "dark",
    themes: {
      dark: {
        dark: true,
        colors: {
          primary: "#5c6bc0",
          secondary: "#26c6da",
          accent: "#ff7043",
        },
      },
    },
  },
});
