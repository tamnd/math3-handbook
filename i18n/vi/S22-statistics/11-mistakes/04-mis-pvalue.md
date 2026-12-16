---
title: "Đọc giá trị p"
source: content/S22-statistics/11-mistakes/04-mis-pvalue.md
source_hash: "b7362cc4"
translator: agent
reviewed_by: ""
---

Một nghiên cứu báo cáo một kết quả [[statistically-significant|có ý nghĩa]] với giá trị p bằng 0.03. Xác suất để giả thuyết không của nó là đúng bằng bao nhiêu? Câu trả lời hấp dẫn, 0.03 hoặc nhiều nhất 0.05, là sai. Mục này cho thấy vì sao, bằng phép đếm của S21.

## Giá trị p không phải là xác suất để giả thuyết không là đúng

[[p-value-school|Giá trị p]] là một xác suất được tính với giả định rằng $H_0$ đúng (@def:tst-pvalue). Xác suất để $H_0$ đúng, khi biết kết quả của ta, là một xác suất có điều kiện khác, và S21 đã cho thấy $P(A \mid B)$ và $P(B \mid A)$ có thể cách xa nhau. Một kết quả dương tính của một xét nghiệm y khoa có thể nhiều khả năng nhất là một [[false-positive|dương tính giả]] khi bệnh hiếm gặp (@ex:bay-table). Điều tương tự xảy ra với các kiểm định ý nghĩa.

::: example ex:mis-thousand (Một nghìn kiểm định)
Các con số của ví dụ này là bịa ra. Một ngành khoa học kiểm định 1000 giả thuyết không trong một năm. Trong 100 trường hợp có một hiệu ứng thật, và trong 900 trường hợp còn lại, $H_0$ đúng. Mỗi kiểm định dùng mức $\alpha = 0.05$. [[power-of-a-test|Lực]] của mỗi kiểm định đối với hiệu ứng thật của nó là 0.8. Khi đó 80 trong 100 hiệu ứng thật cho một kết quả có ý nghĩa. Khoảng 5% của 900 giả thuyết không đúng cũng cho một kết quả có ý nghĩa, tức là 45 kiểm định. Vậy có $80 + 45 = 125$ kết quả có ý nghĩa, và 45 kết quả trong số đó đến từ một $H_0$ đúng (@fig:mis-pvalue). Đó là $\frac{45}{125} = 36\%$, chứ không phải 5%.
:::

::: figure fig:mis-pvalue {fig=s22-mis-pvalue width=1}
1000 kiểm định bịa ra của @ex:mis-thousand, mỗi kiểm định là một ô vuông. Trong 125 kết quả có ý nghĩa, 80 kết quả đến từ các hiệu ứng thật và 45 kết quả đến từ các giả thuyết không đúng.
:::

Phần các hiệu ứng thật trong tất cả các giả thuyết đóng vai trò của [[base-rate|tỉ lệ nền]] trong S21.

::: proposition prop:mis-false-share (Các kết quả có ý nghĩa từ các giả thuyết không đúng)
Trong nhiều giả thuyết được kiểm định, giả sử một phần $f$ với $0 < f < 1$ có một hiệu ứng thật, tức là $H_0$ sai. Giả sử mỗi kiểm định dùng mức $\alpha$ và có lực $w$ đối với các hiệu ứng thật. Khi đó phần các kết quả có ý nghĩa đến từ một $H_0$ đúng là
$$ \frac{(1 - f)\,\alpha}{(1 - f)\,\alpha + f\,w} . $$
:::

::: proof
Giả sử có $N$ giả thuyết. Tính trung bình, $(1 - f)N\alpha$ trong $(1 - f)N$ giả thuyết không đúng và $fNw$ trong $fN$ hiệu ứng thật cho một kết quả có ý nghĩa. Phần các kết quả có ý nghĩa đến từ một $H_0$ đúng là $\frac{(1 - f)N\alpha}{(1 - f)N\alpha + fNw}$. Giản ước $N$.
:::

Với $f = 0.1$, $\alpha = 0.05$ và $w = 0.8$, công thức cho $\frac{0.045}{0.045 + 0.08} = 0.36$, như trong ví dụ. @fig:mis-prior cho thấy phần này với $f$ từ 0.01 đến 0.5. Khi các hiệu ứng thật hiếm gặp, phần lớn các kết quả có ý nghĩa đến từ các giả thuyết không đúng. Các nghiên cứu nhỏ, với lực nhỏ, làm tình hình tệ hơn. Với $w = 0.2$ và $f = 0.1$, phần này là $\frac{0.045}{0.045 + 0.02} \approx 0.69$.

::: figure fig:mis-prior {fig=s22-mis-prior width=0.8}
Phần các kết quả có ý nghĩa đến từ các giả thuyết không đúng, theo @prop:mis-false-share, theo phần $f$ các giả thuyết có một hiệu ứng thật, với $\alpha = 0.05$ và lực 0.8 hoặc 0.2.
:::

Năm 2005, John Ioannidis đã dùng phép tính này, với thêm các yếu tố khác như sự thiên lệch của một nghiên cứu, trong một bài báo có tên “Why most published research findings are false” (Vì sao phần lớn các kết quả nghiên cứu được công bố là sai) [@ioannidis2005].

## Nhiều kiểm định và hiệu chỉnh Bonferroni

Chương 10 đã cho thấy một mối nguy thứ hai. Với $k$ kiểm định độc lập ở mức $\alpha$, tất cả đều có $H_0$ đúng, xác suất để có ít nhất một kết quả có ý nghĩa là $1 - (1 - \alpha)^k$ (@prop:tst-many). Với 20 kiểm định ở mức 0.05, xác suất này khoảng 0.64. Một nghiên cứu kiểm định 20 loại thực phẩm xem có liên hệ với một bệnh không, và chỉ báo cáo một loại thực phẩm có ý nghĩa, thì đã tìm ra rất ít.

Cách hiệu chỉnh đơn giản nhất dùng một mức nhỏ hơn cho mỗi kiểm định.

::: definition def:mis-bonferroni (Hiệu chỉnh Bonferroni)
Để thực hiện $k$ kiểm định với một mức chung $\alpha$, **hiệu chỉnh Bonferroni** dùng mức $\frac{\alpha}{k}$ cho mỗi kiểm định. Một kết quả chỉ được gọi là có ý nghĩa nếu giá trị p của nó nhỏ hơn $\frac{\alpha}{k}$.
:::

Cách hiệu chỉnh này đúng cả khi các kiểm định không độc lập. Nó dựa trên chặn trên cho xác suất của một hợp.

::: proposition prop:mis-union (Chặn trên của hợp)
Với các biến cố bất kỳ $A_1, \ldots, A_k$,
$$ P(A_1 \cup \cdots \cup A_k) \leq P(A_1) + \cdots + P(A_k) . $$
:::

::: proof
Ta dùng quy nạp theo $k$. Với $k = 1$, hai vế bằng nhau. Giả sử khẳng định đúng với $k - 1$ biến cố, và đặt $B = A_1 \cup \cdots \cup A_{k-1}$. Theo @prop:eql-at-most cho hai biến cố,
$$ P(B \cup A_k) \leq P(B) + P(A_k) \leq P(A_1) + \cdots + P(A_{k-1}) + P(A_k) , $$
trong đó bước thứ hai dùng khẳng định cho $k - 1$ biến cố. Vì vậy khẳng định đúng với $k$ biến cố.
:::

::: proposition prop:mis-bonferroni (Hiệu chỉnh Bonferroni giữ được mức)
Thực hiện $k$ kiểm định, mỗi kiểm định có xác suất nhiều nhất $\frac{\alpha}{k}$ cho một kết quả có ý nghĩa khi $H_0$ của nó đúng. Nếu cả $k$ giả thuyết không đều đúng, xác suất để có ít nhất một kết quả có ý nghĩa nhiều nhất là $\alpha$.
:::

::: proof
Gọi $A_i$ là biến cố kiểm định $i$ cho một kết quả có ý nghĩa. Khi đó $P(A_i) \leq \frac{\alpha}{k}$ với mỗi $i$. “Có ít nhất một kết quả có ý nghĩa” là hợp của các $A_i$. Theo @prop:mis-union, xác suất của nó nhiều nhất là $k \cdot \frac{\alpha}{k} = \alpha$.
:::

Chứng minh không dùng tính độc lập. Cái giá phải trả là mất lực: mỗi kiểm định cần bằng chứng mạnh hơn. Với 20 kiểm định và $\alpha = 0.05$, mỗi kiểm định dùng mức 0.0025. Cái tên này đến từ Carlo Emilio Bonferroni, người đã chứng minh các bất đẳng thức cho xác suất của một hợp các biến cố vào năm 1936 [@bonferroni1936].

::: pitfall pit:mis-hidden-tests (Những kiểm định không ai báo cáo)
Cách hiệu chỉnh cần số kiểm định thật. Một nhóm thử 20 cách đo một kết quả và chỉ báo cáo cách cho kết quả tốt thì đã thực hiện 20 kiểm định, dù bài báo của họ chỉ cho thấy một. Một tạp chí chỉ in các kết quả có ý nghĩa cũng che giấu theo cách đó những nghiên cứu không tìm thấy gì.
:::

Năm 2016, Hiệp hội Thống kê Hoa Kỳ (American Statistical Association) đã công bố một tuyên bố về giá trị p [@wasserstein2016]. Tuyên bố nói rằng một giá trị p không đo xác suất để giả thuyết là đúng, điều mà mục này giải thích, và cũng không đo độ lớn của một hiệu ứng (@sec:tst-important).

::: check chk:mis-pvalue
1. Trong @ex:mis-thousand, đổi số hiệu ứng thật thành 500 trên 1000. Tìm phần các kết quả có ý nghĩa đến từ một $H_0$ đúng.
2. Một nghiên cứu thực hiện 50 kiểm định với hiệu chỉnh Bonferroni và mức chung 0.05. Mỗi kiểm định dùng mức nào?
3. Một tờ báo viết: “Giá trị p bằng 0.01, nên có 99% khả năng là thuốc có tác dụng.” Hãy giải thích sai lầm.
:::
