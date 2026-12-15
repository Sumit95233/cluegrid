export function AliasPopover({ aliases }: { aliases: string[] }) {
  return <aside>{aliases.join(", ")}</aside>;
}
