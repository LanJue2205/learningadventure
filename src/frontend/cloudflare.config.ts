import { defineConfig } from "cf/config";

export default defineConfig({
	worker: {
		name: "frontend",
		compatibilityDate: "2025-01-01",
		assets: {
			notFoundHandling: "single-page-application",
		},
	},
});
