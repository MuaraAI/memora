// The bundle patch (cordis.patch.yml) mounts `memora mcp` through the
// official @deepseek-ai/dsh-mcp-client service, so no plugin code needs to
// load at runtime. This entry exists because a bundle package declares a
// `main` module; it intentionally registers nothing.
export const name = 'dsh-memora'

export function apply() {}
