---
title: "Những gì đã biết"
source: content/D9-boolean-functions/07-influences-and-juntas/08-kkln-known.md
source_hash: "f1e4b702"
translator: agent
reviewed_by: ""
---

Các định lý của chương này đã mở ra một lĩnh vực lớn. Mục này nêu tên một vài kết quả, mỗi kết quả một đoạn ngắn, kèm theo một nguồn. Ta không chứng minh kết quả nào trong số đó.

## Các bất đẳng thức chặt hơn

Talagrand đã đưa ra giả thuyết về một cận cho căn bậc hai của độ nhạy $s(f, x)$ trong @def:dsen-sensitivity. Eldan và Gross đã chứng minh nó [@eldangross2022]. Có một hằng số tuyệt đối $C > 0$ sao cho với mỗi hàm Boole $f$ không phải hằng,

$$ \mathbb{E}_x \sqrt{s(f, x)} \ge C \operatorname{Var}(f) \Bigl( \ln \Bigl( 1 + \frac{1}{\sum_i \operatorname{Inf}_i[f]^2} \Bigr) \Bigr)^{1/2} . $$

Theo @thm:cauchy-schwarz-expectation và @eq:dsen-mean-sensitivity, vế trái không vượt quá $\sqrt{\mathbf{I}[f]}$. Vậy kết quả này cho $\mathbf{I}[f] \ge C^2 \operatorname{Var}(f)^2 \ln(1 + 1/\sum_i \operatorname{Inf}_i^2)$, và nó còn nói nhiều hơn, vì một hàm có thể có $\mathbf{I}[f]$ lớn chỉ nhờ một ít điểm. Theo phần tóm tắt của bài báo, chứng minh của họ dùng giải tích ngẫu nhiên chứ không dùng tính siêu co.

Eldan, Kindler, Lifshitz và Minzer đưa ra một chứng minh sơ cấp cho các bất đẳng thức của Talagrand và cho kết quả của Eldan và Gross [@eldankindlerlifshitzminzer2025]. Họ cũng làm mạnh thêm định lý Friedgut. Nếu $\mathbb{E}_x[s(f, x)^p]$ bị chặn với một $p$ nào đó thỏa mãn $\frac{1}{2} + \varepsilon \le p \le 1$, thì $f$ gần một junta. Với $p = 1$, đây là @thm:kkln-friedgut, theo @eq:dsen-mean-sensitivity. Với $p < 1$, giả thiết yếu hơn, vì $\mathbb{E}[s^p] \le (\mathbb{E}\, s)^p$.

## Các không gian khác

Bourgain, Kahn, Kalai, Katznelson và Linial đã chứng minh một dạng của @thm:kkln-kkl cho các hàm trên các không gian tích tổng quát [@bourgainetal1992]. Chúng tôi biết điều này từ phần ghi chú của [@odonnell2014, Chapter 8]. Hình lập phương $[0, 1]^n$ với độ đo đều là một không gian như vậy, và một hàm Boole trên nó là hàm chỉ thị của một tập. Chương 8 xét trường hợp các bit lệch.

Benjamini, Kalai và Schramm đã nghiên cứu mô hình thấm với thời gian đi qua đầu tiên (first passage percolation) [@benjaminikalaischramm2003]. Mỗi cạnh $e$ của $\mathbb{Z}^d$ nhận độ dài $a$ hoặc $b$, mỗi giá trị với xác suất $\frac{1}{2}$, một cách độc lập, với $0 < a < b$. Với $d > 1$, họ chứng minh rằng khoảng cách từ $0$ đến $v$ có phương sai không quá $C |v| / \ln |v|$ khi $|v| > 2$, trong đó $C$ phụ thuộc vào $a$, $b$ và $d$. Chứng minh của họ dùng một dạng của bất đẳng thức Talagrand cho các hàm thực trên $\{a, b\}^J$, như trong @thm:kkln-talagrand.

## Liên minh và phép thử

Một liên minh là một tập những người bỏ phiếu cùng bỏ phiếu như nhau. @exr:kkln-coalition chỉ ra rằng trong mỗi quy tắc bỏ phiếu cân bằng và tăng, có một liên minh gồm $O(n / \ln n)$ người bỏ phiếu có thể làm cho kết quả là “đúng” với xác suất ít nhất $0.99$. Theo [@odonnell2014, Section 9.6], Ajtai và Linial đã dựng một hàm cân bằng và tăng chống lại được các liên minh nhỏ. Mỗi tập gồm không quá $\varepsilon n/(\ln n)^2$ người bỏ phiếu làm thay đổi trung bình của hàm không quá $O(\varepsilon)$ [@ajtailinial1993]. Vậy cỡ $n/\ln n$ là đúng, sai khác một thừa số cỡ $\ln n$.

Một phép thử cho các $k$-junta đọc $f$ tại một ít điểm do nó chọn. Với xác suất cao, nó chấp nhận mỗi $k$-junta và bác bỏ mỗi $f$ không $\varepsilon$-gần bất kỳ $k$-junta nào. Blais đã đưa ra một phép thử thích nghi với $O(k \ln k + k/\varepsilon)$ câu hỏi [@blais2009]. Số câu hỏi không phụ thuộc vào $n$.

## Các hàm bị chặn có bậc thấp

Cho $f \colon \{-1, 1\}^n \to [-1, 1]$ có bậc không quá $d$. Aaronson và Ambainis đã đưa ra giả thuyết rằng một biến nào đó có $\operatorname{Inf}_i[f] \ge \operatorname{poly}(\operatorname{Var}(f)/d)$. Trong sách của O'Donnell, kết quả tốt nhất đã biết là $\operatorname{poly}(\operatorname{Var}(f)/2^d)$, của Dinur, Friedgut, Kindler và O'Donnell [@odonnell2014, Section 8.7]. Giả thuyết này quan trọng đối với tính toán lượng tử.

Tính đến ngày 29 tháng 12 năm 2026, có ba bản thảo trên arXiv bàn về giả thuyết này. Turturean khẳng định có một chứng minh với cận $c \operatorname{Var}(f)^{5/2}/d^6$ cho một hằng số tuyệt đối $c > 0$, và nói rằng chứng minh này được tìm ra nhờ các mô hình AI và đã được kiểm tra trong Lean [@turturean2026]. Blanc, Docter, Strassle và Tan trình bày lại chứng minh này [@blancdocterstrassletan2026]. Huffstutler, Miloschewsky và Podder đưa ra một chứng minh ngắn. Chứng minh này chỉ dùng một trường hợp riêng của một bất đẳng thức của Turturean, và họ chứng minh lại trường hợp đó [@huffstutlermiloschewskypodder2026]. Chúng tôi chưa kiểm tra các chứng minh này.

## Những gì chưa biết

Hằng số tốt nhất trong @thm:kkln-kkl chưa được biết. Theo @sec:kkln-kkl, với $n$ lớn, nó nằm giữa $\frac{1}{2}$ và $1$. Mỗi kết quả của chương này đều giả sử rằng các bit là bit cân đối. Chương 8 xét các bit lệch $p$, và ở đó các độ ảnh hưởng kiểm soát các ngưỡng sắc của các tính chất của đồ thị ngẫu nhiên.

::: check chk:kkln-known

1. Tại sao bất đẳng thức của Eldan và Gross ít nhất cũng mạnh bằng $\mathbf{I}[f] \ge C^2 \operatorname{Var}(f)^2 \ln(1 + 1/\sum_i \operatorname{Inf}_i^2)$?
2. Với $p$ nào thì giả thiết $\mathbb{E}[s(f, x)^p] \le K$ yếu nhất, và tại sao?
3. Khẳng định nào của mục này phụ thuộc vào ngày 29 tháng 12 năm 2026?
:::
