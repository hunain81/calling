import { cn } from "@/lib/utils";

// Branded wordmark for the MCFIT / ZEN Intelligence test deployment. This avoids relying on
// the upstream ZEN Intelligence image assets while keeping the layout consistent.
export function BrandLogo({
  className,
  inverse = false,
  mark = false,
}: {
  className?: string;
  inverse?: boolean;
  mark?: boolean;
}) {
  const textClasses = cn(
    "select-none font-black tracking-[0.12em]",
    inverse ? "text-zinc-50" : "text-foreground",
    className
  );

  if (mark) {
    return (
      <div
        className={cn(
          "flex h-8 w-8 items-center justify-center rounded-md border border-border/70 bg-emerald-500/15 font-black text-emerald-400 shadow-inner",
          className
        )}
        aria-label="MCFIT"
      >
        M
      </div>
    );
  }

  return (
    <div className="flex flex-col items-start gap-1">
      <div className={textClasses}>MCFIT</div>
      <div className={cn("text-[10px] font-medium uppercase tracking-[0.28em]", inverse ? "text-zinc-400" : "text-muted-foreground")}>
        Powered by ZEN Intelligence
      </div>
    </div>
  );
}
