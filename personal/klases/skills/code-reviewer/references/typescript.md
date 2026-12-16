# TypeScript review

Read this when the change adds or edits `.ts`, `.tsx`, `.mts` or `.cts` files. It lists what a type-aware reader catches and a linter does not: places where the types say one thing and the runtime does another, patterns that make TypeScript code fragile, side effects hidden in code that looks pure, and logic that would be easy to test if it were moved into a pure function.

Judge each hit with the [review contract](review-contract.md). A hit with a reachable trigger and a consequence is a defect. A hit whose cost is to the reader or to testing is a maintainability suggestion. A hit that is neither is not reported. Rules that the repo's linter already enforces (`ts-review-lint`, ESLint, oxlint, `tsc --strict`) are skipped unless the change disables them with a directive comment, which is itself a finding.

## Type-system escapes

The compiler stops checking at each of these. Trace the value to where it came from and ask what happens when it is not the type the code claims.

- `as T` on a value that can be something else: a JSON body, a query result, `event.target`, an index lookup, a narrowed union. `as unknown as T` and `as any` are always worth a look.
- Non-null assertion `!` on a value that is `null` or `undefined` on a reachable path: a `find()` result, a `Map.get()`, an optional prop, a ref before mount.
- `any`, explicit or implicit through an untyped dependency, `JSON.parse`, `catch (e)`, or `Object.keys` loops; and `any` that leaks out through a return type into typed callers.
- Data crossing a trust boundary (HTTP request or response, `localStorage`, URL params, message payloads, env vars, third-party SDK results) typed by declaration instead of validated by a schema or a guard.
- A user-defined type guard (`x is T`) or assertion function (`asserts x is T`) whose body checks less than the type promises.
- `@ts-ignore`, `@ts-expect-error` or `eslint-disable` added without a reason, or covering more than the line that needs it.
- Index access treated as defined (`arr[i]`, `record[key]`) where `noUncheckedIndexedAccess` is off and the key can miss.
- Optional properties used for states that are really exclusive: `{ loading?: boolean; data?: T; error?: E }` allows `data` and `error` together. A discriminated union makes the invalid state unrepresentable.
- `enum` or string literal unions widened to `string` at a boundary, so a typo compiles.

## Correctness anti-patterns

- `switch` or `if` chains over a union without an exhaustiveness check (`satisfies never` or an `assertNever` default), so a new member falls through silently.
- `||` used for a default where `0`, `""` or `false` are valid values; `??` is meant.
- Truthiness checks on numbers or strings (`if (count)`, `if (id)`) where zero or empty string is a valid value.
- Equality on objects, arrays or `Date` by reference where value equality is meant; `Date` compared with `==`.
- Floating promises: an async call not awaited, returned or explicitly voided, so its errors are unhandled and its ordering is assumed.
- `async` callbacks passed to `forEach`, `map` without `Promise.all`, `filter`, `setTimeout` or event emitters that ignore the returned promise.
- `Promise.all` where one failure should not discard the others (`Promise.allSettled`), or sequential `await` in a loop where order does not matter.
- `try`/`catch` that catches, logs and continues where the caller needs to know; `catch` that rethrows a new error without `cause`.
- Mutation of arguments, props, state, shared module-level arrays or objects, or values from a cache; `sort()`, `reverse()` and `splice()` on an array the caller still holds.
- Time and locale: `new Date()` parsed from a string without a zone, date arithmetic in local time where UTC or the venue's zone is meant, `toLocaleString` without an explicit locale in logic.
- Floating-point arithmetic on money; rounding in more than one place.
- Spread or `Object.assign` that silently overwrites a field, or shallow copies where nested data is later mutated.
- Branches the types already rule out: the `else` or `: fallback` left after narrowing a union, or `?.`/`??` on a value typed non-nullable. Open the union's definition, generated types included, and count its members before deciding a branch can run.

## React and hook anti-patterns

Apply when the change touches components or hooks.

- `useEffect` used to derive state from props or other state, where computing the value during render (or `useMemo`) is enough.
- Effect dependency arrays that omit a used value (stale closure) or include a value recreated every render (effect runs every render).
- Effects that subscribe, fetch or start timers without cleanup, or that race when inputs change (no abort or ignore flag).
- State that duplicates a prop or another piece of state and can drift from it.
- Keys from array indexes on lists that reorder, filter or insert.
- Components defined inside other components, so they remount every render.
- Handlers that close over state and are called later (timers, subscriptions) without the latest value.

## Side effects at code level

A side effect is anything a function does besides returning a value: I/O, logging, mutating an argument or shared state, reading the clock, randomness, the environment or a global. Find the ones the code does not make visible.

- A function whose name or return type reads as a query (`get`, `compute`, `format`, `is`, `to`) that also writes, logs, caches, emits an event or mutates its input.
- Module-level code that runs on import: reading env vars, opening clients, registering handlers, starting timers.
- Hidden inputs: `Date.now()`, `new Date()`, `Math.random()`, `process.env`, `window`, singletons or a module-level cache read inside logic, so the same arguments give different results.
- Order dependence: a function that is only correct when another one ran first, with nothing in the types or names saying so.
- Getters, `toString`, or decorators with effects.
- Caching or memoising that keys on part of the input, or never invalidates.

Each one is a defect when a caller can be hurt by it on a reachable path (double write on retry, wrong result when called twice, stale cache). Otherwise it is a maintainability suggestion that names the reader's surprise.

## Testability: move logic into a pure function

When changed code mixes a decision with I/O, the decision can only be tested by mocking the I/O. Look for logic that could be a pure function: same output for the same input, no I/O, no hidden inputs, no mutation.

Signs:

- A service method, resolver, handler, hook or component that fetches, then branches on the data, then writes; the branching is the behaviour worth testing.
- Tests for the change that mock a repository, client or clock only to reach a calculation, or that assert on calls instead of results.
- Calculations (prices, availability, permissions, date ranges, validation, mapping between shapes) written inline in a component body or a database transaction.
- `Date.now()` or config read in the middle of the logic instead of passed in.
- A precedence or fallback chain that decides what the user sees (first of a translated key, a server message, a default), inside a hook or component.
- A pure helper the change adds but keeps file-private and untested. Suggest exporting it and name its table cases.

Write the suggestion with the extraction spelled out: the pure function's name, its parameters (including the clock or config value passed in), its return type, and what stays in the shell. Example: "`applyDiscount` reads `Date.now()` and the repository inside the price loop, so testing the weekend rule needs a mocked clock and repository. Extract `discountFor(booking: Booking, now: Date, rules: DiscountRule[]): Money` and keep the fetch and save in `applyDiscount`." Name the cases the pure function would let a table test cover. Priority is **should** when the logic carries business rules the change touches, **consider** otherwise.

Do not suggest extraction for a function that only forwards to I/O, or where the pure part is a single expression, unless that expression encodes a precedence or mapping the user sees.

## Simpler code

Report only with a named replacement and the behaviour it must keep.

- Reimplemented standard library or platform features: `Intl` formatting, `structuredClone`, `Array.prototype.at`/`findLast`/`toSorted`, `Object.groupBy`, `URLSearchParams`, `AbortController`, or a helper the repo already has.
- A new dependency for what a few lines or an installed package does.
- An interface with one implementation, a factory with one product, a generic with one instantiation, a config option nobody sets.
- Types written by hand that could be derived: `ReturnType`, `Parameters`, `Pick`, `Omit`, `z.infer`, generated GraphQL types.
- Dead code, unused exports, or scaffolding "for later".
