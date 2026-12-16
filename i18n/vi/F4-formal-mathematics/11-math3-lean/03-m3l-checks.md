---
title: Các bước kiểm tra
source: content/F4-formal-mathematics/11-math3-lean/03-m3l-checks.md
source_hash: "404cd8cd"
translator: agent
reviewed_by: ""
---

Một liên kết hứa hẹn nhiều hơn một cái tên. Ở cấp phổ thông và đại học, khai báo được liên kết phải có một chứng minh đầy đủ chỉ dùng ba tiên đề chuẩn của @def:tac-standard-axioms. Không ai có thể kiểm tra điều này bằng cách đọc 1398 khai báo. Các chương trình kiểm tra nó, trên mỗi thay đổi.

## Tiên đề và sorry

Chương trình `lake exe checkaxioms` import các thư viện và thu thập các tiên đề của mỗi khai báo của gói. Nó thất bại khi một khai báo dùng một tiên đề ngoài `propext`, `Classical.choice` và `Quot.sound`. Tiên đề `sorryAx`, dấu vết của `sorry`, chỉ được phép ở một chỗ: trong một khai báo của `Exercises` không mang nhãn, tức là trong một khung bài tập.

::: proposition prop:m3l-axioms-check (Những gì checkaxioms chấp nhận) {lean="none: a fact about a tool, not a statement in Lean"}
Cho $d$ là một khai báo của một thư viện chính hoặc của `Solutions`. Khi đó `checkaxioms` chấp nhận $d$ khi và chỉ khi mỗi tiên đề mà `#print axioms d` liệt kê là một trong `propext`, `Classical.choice` và `Quot.sound`.
:::

::: proof
Lệnh `#print axioms` gọi hàm `collectAxioms` của Lean trên $d$ và in kết quả của nó. Chương trình `checkaxioms` gọi cùng hàm đó trên $d$, trong một môi trường chứa $d$ và mọi thứ mà $d$ dùng, nên nó nhận được cùng danh sách. Sau đó nó từ chối $d$ khi danh sách có một tiên đề $a$ không được phép. Bên ngoài `Exercises`, $a$ được phép khi và chỉ khi nó là một trong ba tiên đề chuẩn. Vậy $d$ bị từ chối khi và chỉ khi danh sách được in ra có một tiên đề khác.
:::

Mệnh đề này là một sự kiện về hai chương trình, không phải về toán học, nên nó không có dạng Lean. Thư viện kiểm thử có một định lý với `sorry` và một định lý với một tiên đề thêm, và trên thư viện đó chương trình báo cáo như sau.

```text
Math3Test.double_ne_one (Math3Test) uses [Math3Test.fixtureAxiom]
Math3Test.fixtureAxiom (Math3Test) uses [Math3Test.fixtureAxiom]
Math3Test.open_case (Math3Test) uses [sorryAx]
checkaxioms: 26 declaration(s) checked, 3 use an axiom that is not allowed
```

Một tiên đề phụ thuộc vào chính nó, nên tiên đề của bài kiểm thử cũng bị báo cáo. Có những tiên đề khó thấy hơn. Tactic `native_decide` chạy mã đã biên dịch và tin vào câu trả lời của nó, và Lean ghi lại sự tin cậy này như một tiên đề.

```lean
theorem two_pow_ten : (2 : ℕ) ^ 10 = 1024 := by
  native_decide

#print axioms two_pow_ten
```

```text
'two_pow_ten' depends on axioms: [propext, two_pow_ten._native.native_decide.ax_1_1]
```

Vậy `checkaxioms` từ chối `native_decide`. Tactic `decide` chứng minh cùng sự kiện đó trong hạt nhân, với `propext` là tiên đề duy nhất của nó.

## Các import

Chương trình `lake exe checkimports` đọc các dòng `import` của mỗi tệp và đối chiếu chúng với `volumes.json`. Nó chỉ đọc văn bản nguồn, nên nó chạy trong một giây và trước mọi lần dựng. Một tệp của một tập có thể import Lean, Mathlib, Core, tập của chính nó, và các tập mà tập của nó cần, trực tiếp hoặc qua các tập khác. Không tệp nào import toàn bộ `Mathlib`, và không thư viện chính nào import `Exercises` hoặc `Solutions`. Các bài kiểm thử chứa ba tệp cố ý vi phạm các quy tắc này. Trên chúng, chương trình báo cáo 8 vấn đề, trong đó có các vấn đề sau.

```text
Math3/A1/Bad.lean: import Mathlib: import the narrow Mathlib modules, not `Mathlib`
Math3/A1/Bad.lean: import Math3.A2.Basic: A1 does not require A2 in volumes.json
Math3/Core/Bad.lean: import Math3.F1.Basic: Math3.Core imports only Lean, Std, Batteries and Mathlib
```

## Bài kiểm thử chuẩn

Bản thân chương trình `bookexport` cũng cần một bài kiểm thử. Một *bài kiểm thử chuẩn* (golden test) chạy một chương trình trên một đầu vào cố định và so sánh đầu ra của nó với một tệp được giữ trong kho mã, gọi là tệp chuẩn. Đầu vào là mô-đun kiểm thử `Math3Test.Fixture`, với một khai báo cho mỗi trạng thái, và tệp chuẩn là `tests/golden/fixture.json`. Chương trình không ghi dấu thời gian và sắp xếp các mục của nó, nên cùng một đầu vào cho cùng một tệp, đúng từng byte. Một thay đổi của `bookexport` làm đổi đầu ra sẽ làm bài kiểm thử thất bại cho tới khi có người cố ý cập nhật tệp chuẩn trong cùng pull request.

## Kịch bản kiểm tra

**Tích hợp liên tục** là cách làm chạy mọi bước kiểm tra của một dự án trên mỗi thay đổi được đề xuất, trên một máy sạch, trước khi thay đổi được hợp nhất. Trong math3-lean, một kịch bản shell, `scripts/ci.sh`, chạy mọi bước kiểm tra theo thứ tự và dừng ở lần thất bại đầu tiên. GitHub chạy kịch bản này trên mỗi pull request, và cùng kịch bản đó được chạy bằng tay trên một máy chủ của dự án. @fig:m3l-ci cho thấy các bước.

::: figure fig:m3l-ci {fig=f4-m3l-ci width=1.0}
Các bước của `scripts/ci.sh` theo thứ tự, với số giây mà mỗi bước mất trong một lần chạy tại điểm ghim, khi đã có sẵn các tệp đã biên dịch của các lần chạy trước. Bước đầu tiên tìm trong văn bản các dấu gạch ngang và các lối thoát như `sorry`, `axiom` và `native_decide` trong các thư viện chính và trong Solutions. Các bước kiểm tra tiên đề và import cũng chạy một lần trên các tệp phải thất bại, để một bước kiểm tra bị hỏng không thể lặng lẽ vượt qua.
:::

Các thư viện chính được dựng với `--wfail`, tùy chọn biến mỗi cảnh báo thành một lỗi. Vì vậy một tệp có `sorry` làm lần dựng thất bại, và một tệp dùng một tên đã lỗi thời (Mục 11.4) cũng vậy.

Bước cuối cùng ghi `book.json`. Trong lần chạy của @fig:m3l-ci, `checkaxioms` đã kiểm tra 4948 khai báo, và tệp `book.json` mà kịch bản ghi ra giống hệt, đúng từng byte, bản sao trong sổ tay. Vậy bất kỳ ai có commit được ghim đều có thể dựng lại tệp mà sách dùng và so sánh.

::: check chk:m3l-checks
1. Một định lý của A1 được chứng minh bằng `native_decide`. Những bước nào của kịch bản từ chối nó?
2. Vì sao kịch bản chạy `checkaxioms` trên mô-đun kiểm thử, nơi nó phải thất bại?
3. Vì sao `bookexport` không được ghi dấu thời gian?
:::
