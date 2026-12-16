---
title: Điểm ghim
source: content/F4-formal-mathematics/11-math3-lean/04-m3l-pin.md
source_hash: "8a68d471"
translator: agent
reviewed_by: ""
---

Lean và Mathlib thay đổi mỗi tháng. Một chứng minh biên dịch được hôm nay có thể thất bại với phiên bản sau, và một phát biểu đã in trong sách không được thay đổi dưới tay người đọc. Vì vậy math3-lean, và cùng với nó là cuốn sách, cố định các phiên bản mà chúng dùng.

## Ba tệp cố định các phiên bản

Tệp `lean-toolchain` của math3-lean chứa một dòng, `leanprover/lean4:v4.36.0`. Công cụ `elan` đọc nó và chạy phiên bản Lean đó trong thư mục, và nó tải phiên bản đó về trước nếu cần [@elan2026]. Khối `[[require]]` của `lakefile.toml` yêu cầu Mathlib tại tag `v4.36.0`. Tệp `lake-manifest.json`, tệp do Lake ghi, chứa commit chính xác của Mathlib và của mỗi gói mà Mathlib cần. Đây là bốn dòng của mục của Mathlib:

```text
   "rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "name": "mathlib",
   "manifestFile": "lake-manifest.json",
   "inputRev": "v4.36.0",
```

Sổ tay không dựng Lean. Tệp `EDITION` của nó nêu một commit của math3-lean cùng các phiên bản của commit đó, và thư mục `lean/` của sổ tay chứa `book.json` của commit đó.

```yaml
lean_repo: tamnd/math3-lean
lean_commit: 58fce46914a4e237680aecf00e44d60c7614a55e
lean_tag: v0.2.8
mathlib_tag: v4.36.0
lean_toolchain: leanprover/lean4:v4.36.0
```

::: definition def:m3l-toolchain-pin (Ghim bộ công cụ) {lean="none: a set of version numbers in files, not a Lean object"}
Việc **ghim bộ công cụ** của một dự án Lean là một lựa chọn gồm một phiên bản của Lean và một commit của mỗi gói mà dự án dùng, được ghi trong các tệp của dự án. Với nó, mỗi bản checkout của cùng một commit của dự án được dựng với cùng các phiên bản. Điểm ghim của một ấn bản của cuốn sách này là commit của math3-lean trong `EDITION`, cùng với điểm ghim của math3-lean tại commit đó.
:::

Công cụ `mhb check` của sổ tay so sánh `EDITION` với các trường `commit`, `toolchain` và `mathlib` của `lean/book.json`, và thất bại khi chúng khác nhau.

## Lần nâng cấp hằng tháng

Lean có một bản phát hành khoảng mỗi tháng: v4.35.0 ngày 12 tháng 10 năm 2026, v4.36.0 ngày 16 tháng 11 năm 2026 và v4.37.0 ngày 14 tháng 12 năm 2026 [@leanreleases2026]. Mathlib tạo một tag cùng tên cho mỗi bản phát hành. Quy tắc của dự án là điểm ghim không bao giờ chậm hơn hai bản phát hành. Vào lúc viết, nó chậm một bản phát hành.

Một lần nâng cấp là một pull request riêng trong math3-lean. Nó đổi `lean-toolchain` và tag trong `lakefile.toml`, chạy `lake update` để ghi manifest mới, chạy `lake exe cache get` để tải Mathlib đã biên dịch, rồi chạy `scripts/ci.sh`. Khi mọi bước kiểm tra đều qua, một tag mới của math3-lean theo sau. Một pull request thứ hai trong sổ tay dời `EDITION`, chép `book.json` mới, và vượt qua `mhb check`.

## Những gì một lần nâng cấp làm hỏng

Phần lớn các chỗ hỏng đến từ các bổ đề bị đổi tên. Khi Mathlib đổi tên một bổ đề, nó giữ tên cũ trong một thời gian như một bí danh lỗi thời, một tên thứ hai trỏ tới tên mới và mang ngày đổi tên [@mathlibstyle2026]. Ví dụ, Mathlib đổi tên `Nat.infinite_setOf_prime` thành `Nat.infinite_setOfPred_prime` ngày 9 tháng 7 năm 2026:

```text
@[deprecated (since := "2026-07-09")] alias infinite_setOf_prime := infinite_setOfPred_prime
```

Một chứng minh dùng tên cũ vẫn biên dịch được, kèm một cảnh báo.

```text
warning: `Nat.infinite_setOf_prime` has been deprecated: Use `Nat.infinite_setOfPred_prime` instead
```

Lean thêm một gợi ý với tên mới. Dưới `--wfail`, cảnh báo làm lần dựng thất bại, nên sự lỗi thời lộ ra ở lần nâng cấp đầu tiên sau khi đổi tên. Cách sửa là dùng tên mới.

```lean
example : {p | Nat.Prime p}.Infinite :=
  Nat.infinite_setOfPred_prime
```

Hướng dẫn phong cách của Mathlib cho phép xóa bí danh sau sáu tháng. Khi đó một dự án đã bỏ qua cảnh báo sẽ gặp một lỗi: tên cũ là một hằng không xác định, và lỗi không còn nêu tên mới. @fig:m3l-pin-bump cho thấy ba giai đoạn. Đây là một lý do của quy tắc hai bản phát hành.

::: figure fig:m3l-pin-bump {fig=f4-m3l-pin-bump width=1.0}
Một bổ đề bị đổi tên qua các phiên bản của Mathlib. Trước khi đổi tên, tên cũ là bổ đề. Sau đó, tên cũ là một bí danh lỗi thời: chứng minh biên dịch được kèm một cảnh báo, và `--wfail` dừng lần dựng. Khi bí danh bị xóa, chứng minh thất bại. Cách sửa, màu xanh mòng két, dùng được ở mỗi giai đoạn sau khi đổi tên.
:::

Các chỗ hỏng khác hiếm hơn: một tactic như `simp` dùng một tập bổ đề đã thay đổi, một thể hiện bị dời chỗ, hoặc một chứng minh trở nên chậm hơn. Các nhãn không bao giờ thay đổi. Một khai báo Lean của math3-lean bị đổi tên làm đổi trường `name` trong `book.json`, và không đổi gì trong văn bản.

::: check chk:m3l-pin
1. Tệp nào cho `elan` biết chạy Lean nào, và tệp nào chứa commit của Mathlib?
2. Một chứng minh dùng một bổ đề mà Mathlib đánh dấu lỗi thời ngày 1 tháng 3. Từ ngày nào Mathlib có thể xóa tên cũ?
3. Vì sao một dự án dựng với `--wfail`, dù một tên lỗi thời vẫn còn dùng được?
:::
