export function formatApiError(err, fallback = "Ошибка запроса") {
  const d = err.response?.data?.detail;
  if (typeof d === "string") return d;
  if (Array.isArray(d)) return d.map((x) => x?.msg ?? "").filter(Boolean).join(" ") || fallback;
  return fallback;
}
