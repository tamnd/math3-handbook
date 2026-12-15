---
title: Tìm kiếm bằng lời
source: content/F4-formal-mathematics/06-lemma-search/04-srch-words.md
source_hash: "da5ac1a2"
translator: agent
reviewed_by: ""
---

Tìm theo tên hoặc theo mẫu cần các ký hiệu của phát biểu. Có khi bạn chỉ biết một định lý qua tên của nó trong một cuốn sách, chẳng hạn “định lý giá trị trung bình Cauchy”, và bạn không biết Mathlib viết nó thế nào. Khi đó hãy tìm bằng lời.

## LeanSearch

LeanSearch là một công cụ tìm kiếm cho Mathlib bằng lời, được xây dựng tại Đại học Bắc Kinh [@gao2024leansearch]. Các tác giả của nó đã dịch mỗi phát biểu hình thức của Mathlib thành một phát biểu không hình thức bằng tiếng Anh với một mô hình ngôn ngữ, và lưu các cặp đó vào một cơ sở dữ liệu. Một truy vấn trước hết được làm cho dài hơn và chính xác hơn, cũng bằng một mô hình ngôn ngữ, rồi được so với các phát biểu không hình thức theo độ giống nhau về nghĩa, chứ không phải về từ ngữ. Vậy truy vấn “Cauchy mean value theorem” tìm ra bổ đề `exists_ratio_deriv_eq_ratio_slope`, có tên không chứa từ nào trong số đó. Ở phiên bản cố định, phát biểu của nó là:

```text
exists_ratio_deriv_eq_ratio_slope (f : ℝ → ℝ) {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
  (hfd : DifferentiableOn ℝ f (Set.Ioo a b)) (g : ℝ → ℝ) (hgc : ContinuousOn g (Set.Icc a b))
  (hgd : DifferentiableOn ℝ g (Set.Ioo a b)) : ∃ c ∈ Set.Ioo a b, (g b - g a) * deriv f c = (f b - f a) * deriv g c
```

Nói bằng lời: nếu $f$ và $g$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$, thì có một $c$ trong $(a, b)$ với $(g(b) - g(a))\, f'(c) = (f(b) - f(a))\, g'(c)$. Đây là định lý trong sách, ở một dạng không có phép chia, nên nó không cần giả thiết $g'(c) \ne 0$.

Thư viện `LeanSearchClient` của Mục 6.3 gửi một truy vấn bằng lời từ tệp:

```text
#leansearch "Cauchy mean value theorem."
```

Các câu trả lời trở về dưới dạng các dòng `#check` với các tên, theo thứ tự điểm số của chúng. Một lần tìm kiếm bằng lời cho một danh sách các ứng viên có lẽ đúng, không phải một chứng minh. Hãy kiểm tra mỗi câu trả lời bằng `#check` và đọc phát biểu của nó. Một mô hình có thể xếp hạng cao một bổ đề có phát biểu gần với truy vấn về lời nhưng khác ở một giả thiết.

## Các dịch vụ đến rồi đi

Một dịch vụ web phụ thuộc vào một máy chủ mà ai đó trả tiền và duy trì. Vào ngày viết sách, trang web của LeanSearch mở được, nhưng mỗi lần tìm kiếm đều thất bại với `Internal Server Error`, và lệnh `#leansearch` thất bại với `Could not parse response from LeanSearch server`. Một công cụ tìm kiếm bằng lời trước đó, Moogle, đã đóng cửa. `LeanSearchClient` đã bỏ hỗ trợ cho nó vào tháng 10 năm 2025. Một dịch vụ thứ ba, LeanStateSearch, nhận chính mục tiêu: tactic `#search` không kèm lời gửi mục tiêu hiện tại tới dịch vụ đó.

Vậy hãy học các phương pháp của Mục 6.1 tới Mục 6.3, là các phương pháp chạy được trên máy tính của chính bạn, và dùng các dịch vụ như một sự trợ giúp. Tài liệu và mã nguồn, được nói tới tiếp theo, thì luôn có sẵn.

## Tài liệu

Tài liệu của Mathlib là một trang web được tạo từ mã nguồn, với một trang cho mỗi mô-đun [@mathlib2026]. Trang đó liệt kê mỗi khai báo cùng phát biểu và chuỗi tài liệu của nó, theo thứ tự của tệp. Nó có một ô tìm kiếm cho các tên, tìm ra một tên từ bất kỳ phần nào của tên đó.

Mỗi mô-đun bắt đầu bằng một chuỗi tài liệu mô tả tệp. Đây là phần đầu của mô-đun về hàm lôgarit:

```text
# Real logarithm

In this file we define `Real.log` to be the logarithm of a real number. As usual, we extend it from
its domain `(0, +∞)` to a globally defined function. We choose to do it so that `log 0 = 0` and
`log (-x) = log x`.
```

Đây là quy ước của Mục 6.1, bằng lời của các tác giả: `Real.log` có một giá trị tại mỗi số thực. Nhiều chuỗi tài liệu của mô-đun có các tiêu đề “Main definitions” và “Main statements”, liệt kê các tên quan trọng của tệp. Hãy đọc chúng trước.

## Mã nguồn

Mã nguồn của Mathlib nằm trong dự án của bạn, ở `.lake/packages/mathlib`. Một lần tìm kiếm bằng `grep` ở đó tìm ra một từ trong mỗi phát biểu và mỗi chứng minh, cùng tệp và dòng. Lần tìm kiếm sau liệt kê các định lý có tên chứa `log` rồi đến `sub_one`:

```text
$ cd .lake/packages/mathlib
$ grep -rnE "^theorem [a-z_]*log[a-z_]*sub_one" Mathlib | cut -d" " -f1-2
Mathlib/Analysis/SpecialFunctions/Log/Basic.lean:259:theorem log_lt_sub_one_of_pos
Mathlib/Analysis/SpecialFunctions/Log/Basic.lean:306:theorem log_le_sub_one_of_pos
Mathlib/RingTheory/PowerSeries/Log.lean:147:theorem subst_log_exp_sub_one
```

Mã nguồn cho thấy những gì tài liệu không cho thấy: chứng minh của mỗi bổ đề, các lời chú thích của tác giả, và các bổ đề nằm gần nó. Lưu ý rằng mã nguồn viết `log x`, không viết `Real.log x`, vì tệp nằm trong không gian tên `Real`. Tìm tên đầy đủ trong mã nguồn sẽ bỏ lỡ nó.

## Hỏi mọi người

Khi mọi cách tìm kiếm đều thất bại, hãy hỏi. Cộng đồng Lean có một máy chủ trò chuyện, Zulip, với một kênh cho câu hỏi “is there code for X?”. Hãy đưa một tệp ngắn biên dịch được, với phát biểu và `sorry`, để người đọc có thể dán nó vào trình soạn thảo. Câu trả lời thường là một tên, hoặc một lý do vì sao Mathlib phát biểu sự kiện ở một dạng khác.

::: check chk:srch-words
1. Vì sao một lần tìm kiếm bằng lời có thể tìm ra một bổ đề có tên không chứa từ nào của truy vấn?
2. Mã nguồn của Mathlib viết `log_le_sub_one_of_pos`, còn tài liệu viết `Real.log_le_sub_one_of_pos`. Vì sao?
3. Hãy nêu hai nơi giúp được bạn khi không có dịch vụ web nào trả lời.
:::
