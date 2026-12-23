---
title: Các chương trình tự in chính mình
source: content/F5-computability/08-computably-enumerable/06-cenum-quines.md
source_hash: "45f26dca"
translator: agent
reviewed_by: ""
---

Một chương trình có thể in ra chính văn bản của nó không? Lần thử đầu tiên viết văn bản bên trong một lệnh in, nhưng khi đó văn bản chứa lệnh in, và lệnh in lại chứa văn bản. Định lý đệ quy cắt đứt vòng lặp lại vô tận này.

::: proposition prop:cenum-quine (Một chương trình xuất ra số hiệu của nó)
Có một $e$ với $\varphi_e(x) = e$ với mọi $x$.
:::

::: proof
Cho $P_b$ trên $(z, x)$ xuất ra $z$, và cho $f(z) = s^1_1(b, z)$. Khi đó $\varphi_{f(z)}$ là hàm hằng $z$, và $f$ toàn phần và tính được. Theo @thm:cenum-recursion, $f$ có một điểm bất động $e$, và $\varphi_e = \varphi_{f(e)}$ là hàm hằng $e$.
:::

::: lean prop:cenum-quine
:::

Một chương trình in ra chính văn bản của nó, không cần đầu vào, là một **quine**, cái tên mà Hofstadter đặt theo nhà triết học W. V. O. Quine [@hofstadter1979]. Chương trình $P_e$ của @prop:cenum-quine là một quine cho các chương trình thanh ghi, với văn bản được thay bằng số hiệu. Ta không in nó ra. Chương trình Add của Chương 1 đã có một số hiệu $99$ chữ số, và $P_e$ phải viết $e$ ở hệ đơn phân vào $R_0$, việc này cần ít nhất $e$ bước.

Trong một ngôn ngữ có chuỗi ký tự, cách dựng rất ngắn. Tệp `quine.go` của gói `examples/F5/ce` được vẽ trong @fig:cenum-quine. Hàm `Quine` của nó làm theo @alg:cenum-quine. Nó giữ văn bản của tệp dưới dạng một khuôn mẫu $s$, với một chỗ trống `%q` ở vị trí của chính khuôn mẫu. Nó trả về `fmt.Sprintf(s, s)`, lệnh này điền vào chỗ trống chuỗi $s$ trong dấu ngoặc kép, với các ký tự xuống dòng, tab và dấu ngoặc kép được thoát. Kết quả chính là tệp đó. Phép kiểm thử `TestQuine` đọc `quine.go` từ đĩa và so sánh nó với đầu ra của `Quine`, từng byte một.

::: algorithm alg:cenum-quine (Quine từ một khuôn mẫu)
1. viết văn bản của chương trình với một chỗ trống ở vị trí của chuỗi chứa $s$, và gọi văn bản này là $s$
2. trong chương trình, gán cho $s$ văn bản này dưới dạng một chuỗi
3. xuất ra $s$ với chỗ trống được điền bằng $s$ trong dấu ngoặc kép, với các ký tự xuống dòng, tab và dấu ngoặc kép được thoát
:::

::: figure fig:cenum-quine {fig=f5-cenum-quine width=1.0}
Một quine bằng Go. Bên trái: khuôn mẫu $s$ như khi được in ra, với chỗ trống `%q`. Bên phải: đầu ra của `Quine()`, trong đó chỗ trống chứa $s$ trong dấu ngoặc kép, ở đây được ngắt thành ba dòng. Đầu ra là tệp `quine.go`.
:::

Quine làm theo chứng minh của định lý đệ quy. Khuôn mẫu $s$ là chương trình $P_v$, mô tả việc cần làm với một văn bản. Lời gọi `Sprintf(s, s)`, đưa cho khuôn mẫu chính bản trích dẫn của nó, là ánh xạ $d(x)$, đưa $x$ cho chính nó. Bổ đề đường chéo của F2 (@thm:inc-diagonal) dựng một câu $\sigma$ nói $\psi(\ulcorner \sigma \urcorner)$ theo cùng cách, từ một công thức có một chỗ trống và hàm $\mathrm{diag}$ thế vào chỗ trống đó. Ba cách dựng là cùng một ý tưởng: sự tự quy chiếu không tốn hơn một phép trích dẫn và một phép thế.

Ý tưởng này có ứng dụng ngoài logic. Một virus máy tính là một chương trình chép chính văn bản của nó vào các tệp khác, và định lý đệ quy bảo đảm rằng một chương trình có thể dùng chính văn bản của nó làm dữ liệu. Trình biên dịch của Thompson là ví dụ kinh điển [@thompson1984]. Nó nhận ra chương trình đăng nhập và biên dịch một cửa hậu vào đó. Nó cũng nhận ra mã nguồn của một trình biên dịch và biên dịch chính nó, kèm cả cửa hậu, vào tệp nhị phân mới. Sau một vòng, mã nguồn của trình biên dịch sạch, và mọi trình biên dịch được dựng từ nó vẫn mang mánh khóe đó. Bước “biên dịch chính nó” là một quine (@exr:cenum-thompson1984).

::: check chk:cenum-quines
1. Vì sao một chương trình không thể tự in chính nó bằng một lệnh in chứa toàn bộ văn bản của nó?
2. Trong chứng minh của @prop:cenum-quine, $P_{f(z)}$ làm gì với đầu vào của nó?
3. Phần nào của quine Go đóng vai trò của $P_v$, và phần nào đóng vai trò của $d$?
:::
