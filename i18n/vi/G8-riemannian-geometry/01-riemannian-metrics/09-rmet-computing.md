---
title: "Tính khoảng cách"
source: content/G8-riemannian-geometry/01-riemannian-metrics/09-rmet-computing.md
source_hash: "6fed3155"
translator: agent
reviewed_by: ""
---

Với các không gian mô hình, khoảng cách có công thức. Với một mêtric tổng quát trên một tập mở của mặt phẳng, ta phải tính khoảng cách bằng số. Một chương trình nhận mêtric dưới dạng một hàm trả về $g_{11}$, $g_{12}$, $g_{22}$ tại một điểm.

Độ dài của đoạn thẳng từ $p$ đến $q$ là $\int_0^1 |q - p|_{p + t(q - p)} \, dt$, trong đó $|v|_x$ là độ dài của $v$ trong mêtric tại $x$. Công thức trung điểm tính tích phân này, và một đường gấp khúc là tổng của các đoạn thẳng. Trong nửa mặt phẳng, đoạn thẳng từ $(-1, 1)$ đến $(1, 1)$ có độ dài $2$, và đường gấp khúc qua $(0, \sqrt2)$ có độ dài $1.8113$. Khoảng cách là $1.76275$ (@ex:rmet-half-plane-distance).

## Đường đi ngắn nhất trên một lưới

Ta chọn hữu hạn điểm và nối một số cặp điểm bằng các cạnh, và trọng số của một cạnh là độ dài của đoạn thẳng của nó. Thuật toán Dijkstra tìm một đường đi có trọng số nhỏ nhất giữa hai điểm, trong tất cả các đường đi trên đồ thị.

::: algorithm alg:rmet-length-grid (Khoảng cách bằng một đồ thị lưới)
1. đầu vào: một mêtric $g$ trên một hình chữ nhật, một lưới có bước lưới $h$ trên đó, một số $m$, hai điểm lưới $p, q$
2. nối hai điểm lưới nếu hiệu của chúng là $h(a, b)$ với các số nguyên tố cùng nhau $|a|, |b| \le m$
3. cho mỗi cạnh trọng số là độ dài của đoạn thẳng của nó, bằng công thức trung điểm
4. đặt $D(p) = 0$ và $D(x) = \infty$ với các điểm lưới khác
5. lấy điểm $x$ có $D(x)$ nhỏ nhất trong các điểm chưa được lấy
6. nếu $x = q$, trả về $D(q)$
7. với mỗi điểm kề $y$ của $x$, thay $D(y)$ bằng số nhỏ hơn trong hai số $D(y)$ và $D(x) + \text{trọng số}(x, y)$, rồi quay lại bước 5
:::

Một bước có ước chung, chẳng hạn $(2, 4)$, là không cần thiết, vì nó gồm hai bước $(1, 2)$. Với $m = 5$ có $80$ bước. Phương thức `Distance` trong `examples/G8/metrics` lưu các điểm trong một hàng đợi, sắp theo $D$.

@fig:rmet-grid so sánh $m = 1$ và $m = 5$ trên một lưới thô. Trên hình vuông $[-1.25, 1.25] \times [0.5, 3]$ với $N$ bước trên mỗi cạnh, ta được:

| $N$ | kết quả với $m = 5$ | phần dôi | phần dôi theo phần trăm |
| --- | --- | --- | --- |
| $50$ | $1.763802$ | $0.001055$ | $0.060$ |
| $100$ | $1.763767$ | $0.001019$ | $0.058$ |
| $200$ | $1.763746$ | $0.000999$ | $0.057$ |

Ở đây, các trọng số theo công thức trung điểm nhỏ hơn một chút so với giá trị đúng. Phần dôi không tiến về $0$. Với $N = 200$ và $m = 1, 2, 3, 5$, nó là $2.61$, $0.69$, $0.23$ và $0.06$ phần trăm. Vậy số hướng quyết định phần dôi, chứ không phải bước lưới.

::: figure fig:rmet-grid {fig=g8-rmet-grid width=1.0}
Các đường đi ngắn nhất trên lưới từ $(-1, 1)$ đến $(1, 1)$ trong nửa mặt phẳng, với bước lưới $\frac18$, vẽ cùng với cung của đường trắc địa. (a) Với $8$ bước của $m = 1$, độ dài là $1.8090$. (b) Với $80$ bước của $m = 5$, độ dài là $1.7672$. Khoảng cách là $1.7627$.
:::

::: pitfall
Khi lưới mịn dần, kết quả không tiến về khoảng cách. Trong mặt phẳng với mêtric phẳng và $m = 5$, đường đi tốt nhất từ $(0, 0)$ đến $(10, 1)$ có độ dài $5 + \sqrt{26} = 10.0990$ trên mỗi lưới, trong khi khoảng cách là $\sqrt{101} = 10.0499$. Để có sự hội tụ, hãy cho $m \to \infty$ và $h \to 0$ với $mh \to 0$.
:::

Giả sử hai bước kề nhau tạo với nhau góc $\alpha$. Một vectơ nằm giữa chúng là một tổng các bội không âm của cả hai. Tổng độ dài của các bội này không quá $\frac{1}{\cos(\alpha/2)}$ lần độ dài của vectơ đó. Khe lớn nhất là $45$ độ với $m = 1$ và $11.31$ độ với $m = 5$, với các thừa số $1.0824$ và $1.0049$. Sai khác một sai số tiến về $0$ cùng với $mh$, cận này đúng với mỗi mêtric bảo giác với mêtric phẳng.

::: check chk:rmet-computing
1. Có bao nhiêu bước $(a, b)$ với $m = 2$?
2. Vì sao với các trọng số chính xác, kết quả của @alg:rmet-length-grid không bao giờ nhỏ hơn khoảng cách?
:::
