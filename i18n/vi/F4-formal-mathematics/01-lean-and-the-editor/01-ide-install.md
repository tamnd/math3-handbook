---
title: Cài đặt
source: content/F4-formal-mathematics/01-lean-and-the-editor/01-ide-install.md
source_hash: "0e829b57"
translator: agent
reviewed_by: ""
---

Một chứng minh trên giấy được người đọc nó kiểm tra. Trong cuốn sách này, một chương trình kiểm tra chứng minh. Mục này nói đó là loại chương trình gì, bạn cài đặt những gì, và làm sao đi từ con số không đến một tệp đầu tiên mà Lean chấp nhận.

::: definition def:ide-proof-assistant (Trợ lý chứng minh) {lean="none: a proof assistant is the system itself, not an object inside it"}
Một **trợ lý chứng minh** là một chương trình máy tính kiểm tra các chứng minh viết trong một ngôn ngữ hình thức. Mỗi định nghĩa, phát biểu và chứng minh được viết trong một ngôn ngữ có các quy tắc chính xác. Chương trình kiểm tra từng bước của từng chứng minh theo các quy tắc của một hệ logic, cho tới tận các tiên đề. Trong lúc bạn viết, nó cho thấy những gì còn phải chứng minh.
:::

Chương trình không tìm ra phần lớn các chứng minh thay bạn. Bạn đưa ra các ý tưởng, và nó kiểm tra rằng các ý tưởng đó tạo thành một chứng minh.

Lean 4 là trợ lý chứng minh của cuốn sách này [@demoura2021]. Nó cũng là một ngôn ngữ lập trình, và phần lớn Lean được viết bằng Lean. Một tệp Lean có thể chứa định nghĩa, phát biểu, chứng minh và chương trình, và Lean đọc tất cả chúng theo cùng một cách. Chương 2 cho thấy vì sao một chứng minh và một chương trình có thể là cùng một loại đối tượng.

## Các phần mà bạn cài đặt

Lean gồm nhiều phần, mỗi phần có việc riêng. @fig:ide-toolchain cho thấy chúng như các tầng, mỗi tầng đứng trên tầng bên dưới.

- `elan` cài đặt các phiên bản Lean và chọn đúng phiên bản cho mỗi dự án. Bạn cài elan một lần. Nó giữ nhiều phiên bản song song.
- Bộ công cụ (toolchain) là một phiên bản của Lean. Nó chứa chương trình `lean`, chương trình kiểm tra một tệp, và chương trình `lake`, chương trình xây dựng một dự án gồm nhiều tệp. Một bộ công cụ có tên như `leanprover/lean4:v4.36.0`.
- Mathlib là thư viện toán học cho Lean [@mathlib2020]. Nó không phải là một phần của Lean. Mỗi dự án dùng nó có bản sao riêng, ở phiên bản mà dự án đó nêu tên.
- Dự án của bạn là một thư mục với các tệp của riêng bạn, cùng hai tệp nhỏ nêu tên phiên bản của Lean và của Mathlib.

::: figure fig:ide-toolchain {fig=f4-ide-toolchain width=1.0}
Bốn tầng bên dưới một dự án Lean. Từ dưới lên: elan, cài đặt và chọn các bộ công cụ; bộ công cụ, với Lean và Lake; Mathlib; và dự án của bạn. Bên phải là tệp cố định phiên bản của mỗi tầng. Các phiên bản là những phiên bản mà cuốn sách này dùng.
:::

Trên các phần này là trình soạn thảo. Lean làm việc tốt nhất với VS Code và tiện ích mở rộng “Lean 4” của nó. Tiện ích khởi động Lean ở chế độ nền, gửi cho nó tệp của bạn mỗi lần bạn gõ, và hiển thị các phản hồi: lỗi bên dưới mã, và trạng thái của chứng minh trong một khung riêng.

## Cài đặt trên máy tính của bạn

Các bước dưới đây theo hướng dẫn chính thức của dự án Lean. Hãy xem `lean-lang.org/install` để biết các thay đổi trước khi bắt đầu.

1. Cài VS Code từ `code.visualstudio.com`.
2. Trong VS Code, mở khung “Extensions”, tìm “Lean 4”, và cài tiện ích của nhà phát hành `leanprover` (mã của nó là `leanprover.lean4`).
3. Tiện ích mở ra một hướng dẫn cài đặt. Hãy làm theo nó. Nó cài elan, và elan cài một bộ công cụ.

Nếu bạn muốn tự tay cài elan, lệnh trên Linux và macOS là lệnh dưới đây. Trên Windows, trang thủ công của hướng dẫn cài đặt cho một lệnh dành cho PowerShell.

```text
curl https://elan.lean-lang.org/elan-init.sh -sSf | sh
```

Sau khi cài, một cửa sổ dòng lệnh mới biết các lệnh `elan`, `lean` và `lake`. Hãy kiểm tra điều này bằng `lean --version`, lệnh in ra phiên bản của bộ công cụ mặc định.

## Một dự án với Mathlib

Lean không có thư viện thì biết các số tự nhiên, danh sách và logic, nhưng không biết các số thực, nhóm hay không gian vectơ. Cho những thứ đó bạn cần Mathlib, và Mathlib cần một dự án. Cách chính thức để tạo một dự án là lệnh dưới đây, chạy trong thư mục nơi dự án sẽ nằm.

```text
lake +leanprover-community/mathlib4:lean-toolchain new my_project math
cd my_project
lake exe cache get
```

Dòng đầu tiên yêu cầu elan cung cấp bộ công cụ mà Mathlib mới nhất dùng, và chạy Lake từ bộ công cụ đó. Từ `new` tạo một dự án, `my_project` là tên của nó, và `math` là khuôn mẫu cho một dự án phụ thuộc vào Mathlib. Sau đó Lake tải mã nguồn của Mathlib vào dự án. Dòng cuối cùng tải dạng đã biên dịch của Mathlib, chiếm vài gigabyte dung lượng đĩa. @sec:ide-project nói mỗi tệp của dự án là gì và vì sao dạng đã biên dịch đáng để tải về.

Bây giờ hãy khởi động VS Code và mở thư mục `my_project` bằng “Open Folder”. Mở tệp `MyProject/Basic.lean`, xóa dòng của nó, và gõ hai dòng dưới đây.

```lean
import Mathlib

#eval 2 + 2
```

Một khung mở ra ở bên phải: khung infoview. Hãy đặt con trỏ ở dòng cuối. Sau vài giây, khung infoview hiện `4`. Lần đầu tiên lâu hơn, vì Lean nạp toàn bộ Mathlib từ đĩa. Nếu bạn thấy `4`, mọi thứ đều chạy.

::: pitfall pit:ide-open-folder (Mở thư mục, không mở tệp)
Nếu bạn mở riêng một tệp `.lean`, VS Code không biết nó thuộc dự án nào. Khi đó Lean dùng bộ công cụ mặc định của nó mà không có Mathlib, và dòng `import Mathlib` báo lỗi. Hãy luôn mở thư mục của dự án, thư mục chứa `lakefile.toml`. Lỗi tương tự xuất hiện khi bạn tạo một tệp mới bên ngoài thư mục dự án.
:::

## Trình soạn thảo web

Bạn có thể thử Lean mà không cần cài đặt gì. Trang `live.lean-lang.org` chạy Lean và Mathlib trên một máy chủ, và hiển thị trình soạn thảo và khung infoview trong trình duyệt web. Hãy gõ hai dòng ở trên vào đó, đặt con trỏ ở dòng cuối, và bạn thấy `4`.

Trình soạn thảo web tốt cho lần thử đầu tiên, cho các đoạn mã ngắn của chương này, và cho một câu hỏi gửi người khác (@sec:ide-help). Nó có giới hạn. Máy chủ chọn phiên bản Lean và Mathlib, và phiên bản đó thay đổi. Các tệp của bạn nằm trong trình duyệt, và bạn không thể tạo một dự án nhiều tệp. Một tệp dài chạy chậm. Hãy dùng nó để bắt đầu, và chuyển sang máy tính của bạn cho Chương 2.

::: check chk:ide-install
1. Mỗi lệnh sau dùng tầng nào trong bốn tầng của @fig:ide-toolchain: `elan`, `lake build`, `lean --version`?
2. Bạn mở riêng tệp `Basic.lean` của dự án, và `import Mathlib` bị gạch chân đỏ. Bạn làm gì?
3. Hãy nêu hai việc mà trình soạn thảo web không làm được còn một bản cài trên máy tính của bạn thì làm được.
:::
