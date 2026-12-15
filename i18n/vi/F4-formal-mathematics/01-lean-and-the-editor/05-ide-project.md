---
title: Một dự án đầu tiên
source: content/F4-formal-mathematics/01-lean-and-the-editor/05-ide-project.md
source_hash: "ea184b63"
translator: agent
reviewed_by: ""
---

Trong @sec:ide-install, lệnh `lake new my_project math` đã tạo một thư mục với một số tệp trong đó. Mục này nói mỗi tệp làm gì, Lake xây dựng một dự án như thế nào, và vì sao một dự án nêu tên chính xác phiên bản của Lean và của Mathlib.

## Các tệp của một dự án

@fig:ide-project-tree cho thấy dự án như Lake đã tạo, sau khi tải Mathlib về. Ba trong số các tệp là của bạn để chỉnh sửa. Các tệp còn lại do Lake viết, hoặc bạn chỉ thay đổi chúng khi bạn đổi phiên bản.

::: figure fig:ide-project-tree {fig=f4-ide-project-tree width=1.0}
Các thư mục và tệp của một dự án Lake mới với Mathlib. Ba tệp mà bạn chỉnh sửa được đóng khung. Tệp `lake-manifest.json` và thư mục `.lake` do Lake tạo ra khi nó tải Mathlib về; đừng chỉnh sửa chúng.
:::

Tệp `lean-toolchain` có một dòng, tên của bộ công cụ. Khi bạn mở thư mục, elan đọc dòng này và khởi động phiên bản Lean đó. Nếu phiên bản chưa được cài, elan cài nó.

```text
leanprover/lean4:v4.36.0
```

Tệp `lakefile.toml` cho Lake biết dự án là gì. Đây là hai phần cuối của tệp mà lệnh đã viết với Lean `v4.36.0`. Các phần phía trên chúng cho tên của dự án và các tùy chọn cho Lean.

```text
[[require]]
name = "mathlib"
scope = "leanprover-community"
rev = "v4.36.0"

[[lean_lib]]
name = "MyProject"
```

Phần `[[require]]` nói rằng dự án cần Mathlib, từ tài khoản `leanprover-community`, ở phiên bản `v4.36.0`. Mathlib có một thẻ mang tên của mỗi phiên bản Lean, và khuôn mẫu đã chọn thẻ mang tên của bộ công cụ. Phần `[[lean_lib]]` nêu tên một thư viện, `MyProject`, mà các tệp của nó là `MyProject.lean` và các tệp trong thư mục `MyProject`.

Tệp `lake-manifest.json` do Lake viết. Nó ghi lại, cho mỗi gói mà dự án cần, chính xác lần commit mà Lake đã tải về: Mathlib và các gói mà Mathlib cần. Một thẻ nêu tên một phiên bản, còn tệp kê khai nói chính xác đó là mã nguồn nào. Nếu bạn giữ dự án trong git, hãy giữ cả tệp kê khai trong git. Khi đó một người khác tải dự án của bạn về sẽ có chính xác các phiên bản của bạn.

## Các tệp nhập các tệp

Thư viện `MyProject` bắt đầu ở tệp `MyProject.lean`. Lúc đầu nó có một dòng, `import MyProject.Basic`. Một tệp mới, chẳng hạn `MyProject/Odd.lean`, cần một dòng của riêng nó ở đó, `import MyProject.Odd`. Các dấu chấm của một lệnh nhập đi theo các thư mục: `MyProject.Odd` là tệp `MyProject/Odd.lean`.

Một tệp có thể nhập một tệp khác của dự án theo cùng cách đó. Nếu `MyProject/Odd.lean` bắt đầu bằng `import MyProject.Basic`, thì nó có thể dùng mỗi tên mà `Basic.lean` định nghĩa. Các lệnh nhập không được đi vòng thành một vòng tròn: nếu `Odd` nhập `Basic`, thì `Basic` không thể nhập `Odd`.

Lệnh `lake build`, chạy trong thư mục của dự án, xây dựng thư viện. Nó kiểm tra mỗi tệp của thư viện, theo một thứ tự trong đó mỗi tệp đứng sau các tệp mà nó nhập. Nó lưu kết quả của mỗi tệp trong thư mục `.lake/build`, và nó in ra mỗi lỗi và cảnh báo mà nó tìm thấy. Một lần `lake build` sạch là phép thử rằng toàn bộ dự án đúng. Trình soạn thảo chỉ kiểm tra các tệp mà bạn mở.

## Bộ nhớ đệm của Mathlib

Lean không đọc mã nguồn của Mathlib mỗi lần bạn viết `import Mathlib`. Nó đọc các tệp đã biên dịch, một tệp `.olean` cho mỗi tệp Lean, chứa các định nghĩa và chứng minh ở một dạng mà Lean nạp nhanh. Mỗi tệp `.olean` được tạo một lần, khi Lean kiểm tra tệp nguồn của nó. @fig:ide-cache cho thấy điều này có nghĩa gì đối với Mathlib.

::: figure fig:ide-cache {fig=f4-ide-cache width=1.0}
Mathlib dưới dạng mã nguồn và dưới dạng các tệp đã biên dịch, ở phiên bản của cuốn sách này, vẽ theo tỉ lệ. 8712 tệp nguồn chứa 2 368 060 dòng trong 118 MB. 8712 tệp đã biên dịch chiếm 5,9 GB. Lệnh `lake exe cache get` tải các tệp đã biên dịch về, để máy tính của bạn không phải tạo ra chúng.
:::

Để tạo các tệp đã biên dịch, Lean phải kiểm tra mọi chứng minh của Mathlib, việc này mất nhiều thời gian trên một máy tính. Dự án Mathlib kiểm tra mỗi phiên bản một lần trên các máy chủ của mình và đặt các tệp đã biên dịch lên mạng. Lệnh `lake exe cache get` tải về các tệp cho chính xác lần commit trong tệp kê khai của bạn. Vậy hãy chạy nó sau mỗi lần thay đổi phiên bản của Mathlib. Nếu `lake build` bắt đầu biên dịch các tệp của Mathlib, hãy dừng nó bằng Ctrl+C và chạy `lake exe cache get` trước.

## Vì sao phiên bản lại quan trọng

Mathlib thay đổi mỗi ngày. Các định lý mới được thêm vào, và các tên cũ thay đổi khi thư viện được sắp xếp tốt hơn. Một chứng minh chạy được với một phiên bản Mathlib có thể thất bại với phiên bản tiếp theo.

::: example ex:ide-renamed (Một tên đã chuyển chỗ)
Một cơ sở của một không gian vectơ (A1, Chương 4) có tên `Module.Basis` trong Mathlib của cuốn sách này. Các phiên bản cũ hơn gọi nó là `Basis`. Ở phiên bản của cuốn sách này, tên cũ là không xác định.

```lean
#check @Module.Basis
```

```text
#check @Basis
```

```text
Unknown identifier `Basis`
```

Một tệp viết cho một Mathlib cũ hơn thất bại ở đây với một định danh không xác định, dù phần toán học của nó vẫn đúng. Mathlib thường giữ một tên cũ một thời gian sau một thay đổi, như một bí danh lỗi thời kèm một cảnh báo nêu tên mới. Về sau tên cũ bị xóa bỏ.
:::

Vì lý do này, mỗi dự án nêu tên phiên bản của nó, và cuốn sách này cũng vậy. Mọi đoạn mã của cuốn sách đã được kiểm tra với Lean `v4.36.0` và Mathlib `v4.36.0`, lần commit `fc4f59e5` ngày 16 tháng 11 năm 2026. Nếu bạn dùng phiên bản này, mọi đoạn mã chạy đúng như được in. Với một phiên bản mới hơn, phần lớn các đoạn mã vẫn chạy, còn các đoạn khác cần một tên mới hay một bước mới.

Để chuyển một dự án sang một phiên bản mới hơn, hãy làm việc đó có chủ đích và trong một bước. Hãy đổi thẻ trong `lakefile.toml` và bộ công cụ trong `lean-toolchain` sang phiên bản mới. Sau đó chạy `lake update`, lệnh tải Mathlib mới về và viết một tệp kê khai mới, và `lake exe cache get`. Cuối cùng, chạy `lake build` và sửa các lỗi từng cái một, bắt đầu từ lỗi đầu tiên.

::: check chk:ide-project
1. Bạn thay đổi tệp nào để dùng một Mathlib mới hơn, và khi đó Lake thay đổi tệp nào?
2. Bạn thêm tệp `MyProject/Sets/Basic.lean`. Dòng nhập cho nó là gì?
3. Một người bạn tải dự án của bạn về và chạy `lake build`, và Lake bắt đầu biên dịch hàng nghìn tệp. Người bạn của bạn đã quên gì?
:::
