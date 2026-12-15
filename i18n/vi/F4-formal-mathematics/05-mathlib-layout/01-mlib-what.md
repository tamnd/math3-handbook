---
title: Mathlib là gì
source: content/F4-formal-mathematics/05-mathlib-layout/01-mlib-what.md
source_hash: "7c1ab8b2"
translator: agent
reviewed_by: ""
---

Một trợ lý chứng minh không có thư viện vẫn kiểm tra được chứng minh, nhưng mỗi người dùng trước hết phải định nghĩa số thực, chứng minh các luật số học, và xây dựng đại số tuyến tính từ đầu. Một thư viện làm việc này một lần, cho mọi người dùng.

**Mathlib** là thư viện toán học của Lean 4. Nó là một kho mã trên GitHub, do một cộng đồng tình nguyện viên viết và duyệt, và nó chứa các định nghĩa, các định lý cùng chứng minh của chúng, và các tactic. Dự án math3-lean của cuốn sách này phụ thuộc vào Mathlib ở một phiên bản cố định: tag `v4.36.0`, commit `fc4f59e5` ngày 2026-11-16. Mỗi con số trong chương này được đếm tại phiên bản cố định đó.

## Nó lớn đến đâu

Một chương trình Lean có thể đọc môi trường, tức bảng của mọi khai báo mà các import mang vào. Chương trình dưới đây đếm các khai báo của những mô-đun có tên bắt đầu bằng `Mathlib`, và bỏ qua các tên mà Lean tạo ra cho việc riêng của nó, chẳng hạn các định nghĩa phụ của một `match`:

```lean
open Lean in
#eval show CoreM Unit from do
  let env ← getEnv
  let mut thms := 0
  let mut defs := 0
  let mut other := 0
  for (n, c) in env.constants.map₁.toList do
    if n.isInternalDetail then continue
    let some i := env.getModuleIdxFor? n | continue
    unless (`Mathlib).isPrefixOf env.header.moduleNames[i.toNat]! do continue
    match c with
    | .thmInfo _ => thms := thms + 1
    | .defnInfo _ => defs := defs + 1
    | _ => other := other + 1
  IO.println s!"theorems {thms}, definitions {defs}, other {other}"
```

```text
theorems 272821, definitions 76734, other 13664
```

Các khai báo còn lại là kiểu quy nạp, hàm tạo, hàm đệ quy và tiên đề, và một thể hiện được tính là một định nghĩa. Trong 11125 mô-đun của môi trường, 8713 mô-đun thuộc về Mathlib: 8712 tệp của thư mục `Mathlib` và tệp `Mathlib.lean`, tệp import tất cả các tệp còn lại. Các tệp có 2 368 060 dòng, kể cả chú thích và dòng trống. Lịch sử git của Mathlib cho tới phiên bản cố định có các commit dưới 877 tên tác giả.

## Nó đã phát triển ra sao

Mathlib bắt đầu vào mùa hè năm 2017, khi phần lớn thư viện lõi của Lean 3 được chuyển ra khỏi kho mã của hệ thống sang một kho mã mới. Mario Carneiro và Johannes Hölzl, tại Đại học Carnegie Mellon, dẫn dắt nó lúc đầu [@mathlib2020]. Hai năm sau nó có 140 000 dòng mã không kể chú thích và dòng trống, 73 người đóng góp và 11 người bảo trì.

Lean 4 không tương thích với Lean 3, nên thư viện phải chuyển đi. Cộng đồng viết một công cụ, mathport, để dịch các tệp Lean 3, và mọi người sửa đầu ra của nó từng tệp một. Việc này trở thành một nỗ lực có phối hợp vào mùa thu năm 2022 [@baanen2025], và việc chuyển đổi được tuyên bố hoàn tất ngày 2023-07-16 [@mathlibport2023]. Sau việc chuyển đổi, công việc tiếp tục trong Mathlib 4, và thư viện Lean 3, nay gọi là mathlib3, được lưu trữ. @fig:mlib-growth cho thấy hai thư viện.

::: figure fig:mlib-growth {fig=f4-mlib-growth width=0.8}
Số dòng Lean trong mathlib3 và trong Mathlib 4, kể cả chú thích, từ năm 2017 tới phiên bản cố định, đếm mỗi sáu tháng từ lịch sử git của hai kho mã. Dải màu là giai đoạn chuyển đổi. Hai đường cong chồng lên nhau ở đó, vì các tệp có mặt trong cả hai thư viện.
:::

## Một thư viện duy nhất

Một thư viện có thể là một lõi nhỏ với nhiều dự án riêng rẽ ở phía trên. Mathlib đi theo hướng kia. Các tác giả của bài báo đầu tiên về Mathlib viết rằng, thay vì xây dựng dự án của mình trên một thư viện lõi chung, các nhà toán học đã “integrated their projects with each other and with mathlib itself” (tích hợp các dự án của họ với nhau và với chính mathlib) [@mathlib2020]. Một kết quả mới về nhóm đi vào thư mục về nhóm, không vào một gói riêng.

Một thư viện duy nhất có một cái giá và một lợi ích. Cái giá: mỗi thay đổi phải giữ cho cả 8712 tệp đúng, và một thay đổi ở một tệp cơ bản khiến Lean phải kiểm tra lại hàng nghìn tệp (Mục 5.3). Lợi ích: mỗi bổ đề nằm ở một chỗ với một tên, và một chứng minh trong đại số tuyến tính có thể dùng một bổ đề của tô pô mà không cần cầu nối giữa hai thư viện. Mục 5.6 trở lại với quy tắc này.

## Một thay đổi đi vào như thế nào

Một thay đổi cho Mathlib đi theo đường đi của @fig:mlib-review. Tác giả làm việc trên một nhánh và mở một pull request trên GitHub. Một chương trình tích hợp liên tục, CI, dựng toàn bộ thư viện cùng thay đổi, chạy các linter của Mục 5.6, và chạy các bài kiểm thử. Người duyệt nhận xét, và tác giả sửa nhánh cho tới khi họ đồng ý. Sau đó một người bảo trì phê duyệt thay đổi. Năm 2025 Mathlib có khoảng 30 người bảo trì, mỗi người phụ trách một số lĩnh vực, và một người duyệt không phải người bảo trì có thể viết “maintainer merge” để nhờ một người bảo trì xem [@baanen2025]. Bước cuối cùng là một bot, bors, dựng lại thay đổi trên nhánh master hiện tại và chỉ hợp nhất nó nếu việc dựng thành công.

::: figure fig:mlib-review {fig=f4-mlib-review width=1.0}
Đường đi của một thay đổi cho Mathlib. CI dựng thư viện và chạy các linter và bài kiểm thử trên mỗi phiên bản của pull request. Một yêu cầu sửa đổi đưa tác giả trở lại nhánh. Sau khi một người bảo trì phê duyệt, bot bors dựng thay đổi trên master một lần nữa, và hợp nhất nó.
:::

Bài báo năm 2025 đếm được khoảng 1500 pull request đang mở cùng lúc [@baanen2025]. Mỗi pull request chờ một người duyệt, nên một pull request nhỏ tuân theo các quy ước của chương này sẽ được nhận sớm hơn.

## Phiên bản cố định

Mathlib thay đổi mỗi ngày, và một bổ đề bạn dùng hôm nay có thể có tên mới vào tháng sau. Vì vậy một dự án cố định một phiên bản, như math3-lean làm với phiên bản cố định của nó, và chuyển sang phiên bản mới khi nó chọn. Các đoạn mã của cuốn sách này biên dịch được tại phiên bản cố định. Với một phiên bản sau, phần lớn vẫn biên dịch được, và số còn lại thất bại với một thông báo nêu tên thay đổi (Mục 5.6).

::: check chk:mlib-what
1. Vì sao chương trình của mục này bỏ qua các tên mà `isInternalDetail` đúng?
2. Số định lý xấp xỉ 3,5 lần số định nghĩa. Hãy nêu một lý do từ cách một thư viện toán học được xây dựng.
3. Vì sao bors dựng lại một thay đổi sau khi CI đã dựng nó?
:::
