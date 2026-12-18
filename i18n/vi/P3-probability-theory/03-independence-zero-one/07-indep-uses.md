---
title: Ứng dụng
source: content/P3-probability-theory/03-independence-zero-one/07-indep-uses.md
source_hash: "b5da1291"
translator: agent
reviewed_by: ""
---

Một luật 0-1 biến một câu hỏi dạng “xác suất là bao nhiêu?” thành câu hỏi “xác suất là $0$ hay $1$?”. Khi đó một đánh giá thô, hay một mô phỏng nghiêng hẳn về một phía, có thể quyết định câu trả lời. Mục này trình bày ba ứng dụng: một chuỗi ngẫu nhiên, sự thấm và các số chuẩn tắc.

## Một chuỗi ngẫu nhiên

::: example ex:indep-sign-series (Chuỗi điều hòa với dấu ngẫu nhiên)
Cho $\varepsilon_1, \varepsilon_2, \ldots$ là các dấu cân đối độc lập, mỗi dấu bằng $\pm 1$ với xác suất $\frac12$, và xét $\sum_n \varepsilon_n / n^a$. Với bốn dãy dấu ứng với các hạt giống từ $11$ đến $14$, chương trình in ra các tổng riêng tại $N = 10^2, 10^3, 10^4, 10^5, 10^6$.

| hạt giống | $a = 1$ | $a = \frac12$ |
| --- | --- | --- |
| $11$ | $1.0591$, $1.0519$, $1.0500$, $1.0468$, $1.0466$ | $1.28$, $0.56$, $0.42$, $0.88$, $0.82$ |
| $12$ | $0.4544$, $0.3579$, $0.3692$, $0.3578$, $0.3630$ | $2.65$, $0.91$, $2.23$, $0.57$, $3.52$ |
| $13$ | $0.3970$, $0.5267$, $0.5274$, $0.5110$, $0.5095$ | $2.52$, $4.05$, $4.48$, $2.34$, $2.05$ |
| $14$ | $-1.0918$, $-1.1432$, $-1.1438$, $-1.1509$, $-1.1509$ | $0.62$, $-0.67$, $-0.94$, $-1.91$, $-2.34$ |

Với $a = 1$, mỗi dãy tổng riêng có vẻ ổn định dần, tại một giá trị khác nhau cho mỗi hạt giống. Với $a = \frac12$, các tổng riêng tiếp tục dịch chuyển khoảng $1$ hoặc hơn.
:::

Biến cố $\{\sum_n \varepsilon_n / n^a \text{ hội tụ}\}$ là một biến cố đuôi của các dấu, nên xác suất của nó bằng $0$ hoặc $1$ theo @thm:indep-kolmogorov-01. Bảng gợi ý giá trị $1$ khi $a = 1$ và $0$ khi $a = \frac12$. Chương 4 chứng minh điều này: với các số hạng độc lập đã quy tâm và $\sum_n \operatorname{Var}(X_n) < \infty$, chuỗi hội tụ hầu chắc chắn. Do đó $\sum_n \varepsilon_n / n^a$ hội tụ hầu chắc chắn khi $a > \frac12$. Khi $a \le \frac12$, chuỗi phân kỳ hầu chắc chắn, theo định lý ba chuỗi của Chương 4. Tổng của chuỗi không phải là một biến đuôi, và bảng cho thấy nó phụ thuộc vào mẫu. Phân phối của nó là một chủ đề của Chương 4.

## Sự thấm

Trong mô hình thấm cạnh trên lưới vuông $\mathbb{Z}^2$, mỗi cạnh nối hai điểm kề nhau là mở với xác suất $p$ và đóng trong trường hợp ngược lại, một cách độc lập. Một cụm mở là một tập các điểm được nối với nhau bởi các cạnh mở. Broadbent và Hammersley đưa ra mô hình này năm 1957 để mô tả dòng chảy của chất lỏng qua một vật liệu xốp [@broadbent1957].

::: example ex:indep-percolation (Băng qua một hình vuông)
Chương trình mở mỗi cạnh của một lưới $L \times L$ điểm với xác suất $p$ và hỏi xem có một đường mở nào nối cạnh trái với cạnh phải hay không. Nó dùng một cấu trúc union-find trên các điểm. Với hạt giống $8$ và $400$ mẫu cho mỗi cặp $(p, L)$, nó tìm được các tỉ lệ băng qua sau:

| $p$ | $L = 10$ | $L = 40$ | $L = 160$ |
| --- | --- | --- | --- |
| $0.4$ | $0.110$ | $0.000$ | $0.000$ |
| $0.5$ | $0.527$ | $0.532$ | $0.482$ |
| $0.6$ | $0.932$ | $1.000$ | $1.000$ |

Khi hình vuông lớn dần, xác suất băng qua tiến tới $0$ với $p = 0.4$ và tới $1$ với $p = 0.6$. Tại $p = \frac12$, nó ở gần $\frac12$.
:::

```go file=examples/P3/zeroone/zeroone.go region=percolation
n := l * l
parent := make([]int, n+2) // the sites, then a left and a right node
for i := range parent {
    parent[i] = i
}
union := func(a, b int) { parent[find(parent, a)] = find(parent, b) }
for y := range l {
    union(y*l, n)       // the left column joins the left node
    union(y*l+l-1, n+1) // the right column joins the right node
    for x := range l {
        if x+1 < l && rng.Float64() < p {
            union(y*l+x, y*l+x+1) // an open horizontal bond
        }
        if y+1 < l && rng.Float64() < p {
            union(y*l+x, (y+1)*l+x) // an open vertical bond
        }
    }
}
return find(parent, n) == find(parent, n+1)
```

@fig:indep-percolation vẽ một mẫu cho mỗi giá trị trong ba giá trị của $p$.

::: figure fig:indep-percolation {fig=p3-indep-percolation width=1.0 panels=3}
Thấm cạnh trên một lưới $60 \times 60$ với $p = 0.4$, $p = 0.5$ và $p = 0.6$, mỗi lưới với hạt giống $7$. Các cạnh mở được vẽ ra, và các cạnh của cụm mở lớn nhất được tô bằng màu nhấn. Với $p = 0.4$, các cụm đều nhỏ. Với $p = 0.6$, một cụm băng qua hình vuông và chứa phần lớn các điểm.
:::

Các cạnh của $\mathbb{Z}^2$ có thể được liệt kê thành một dãy $e_1, e_2, \ldots$, và trạng thái của chúng là các bit độc lập. Biến cố “có một cụm mở vô hạn” không thay đổi khi hữu hạn cạnh thay đổi. Thật vậy, đóng hữu hạn cạnh sẽ cắt một cụm vô hạn thành hữu hạn mảnh, và một trong số đó là vô hạn; mở hữu hạn cạnh sẽ nối hữu hạn cụm lại với nhau. Do đó biến cố này là một biến cố đuôi của các bit, và xác suất của nó bằng $0$ hoặc $1$. Xác suất để một điểm cố định nằm trong một cụm vô hạn, $\theta(p)$, có thể nằm hẳn giữa $0$ và $1$, vì biến cố này phụ thuộc vào các cạnh gần điểm đó.

Xác suất có một cụm vô hạn không giảm theo $p$, nên có một giá trị tới hạn $p_c$ sao cho xác suất bằng $0$ ở dưới nó và bằng $1$ ở trên nó. Năm 1960, Theodore Harris chỉ ra rằng không có cụm vô hạn tại $p = \frac12$, nên $p_c \ge \frac12$ [@harris1960]. Năm 1980, Harry Kesten chứng minh rằng $p_c = \frac12$ cho mô hình thấm cạnh trên $\mathbb{Z}^2$ [@kesten1980]. Việc băng qua một hình vuông cố định, như trong @ex:indep-percolation, không phải là một biến cố đuôi, và xác suất của nó nằm hẳn giữa $0$ và $1$.

## Số chuẩn tắc

Cho $U$ có phân phối đều trên $[0, 1)$ với các chữ số nhị phân $D_1, D_2, \ldots$, là các bit cân đối độc lập theo @prop:pspace-three-models. Số $U$ là chuẩn tắc trong cơ số $2$ nếu mỗi khối $k$ chữ số xuất hiện trong các chữ số của $U$ với tần suất $2^{-k}$, với mọi $k$. Biến cố $U$ chuẩn tắc trong cơ số $2$ là một biến cố đuôi của các chữ số. Việc thay đổi hữu hạn chữ số làm mỗi số đếm khối thay đổi một lượng bị chặn, và điều này không làm thay đổi các tần suất. Do đó xác suất của tính chuẩn tắc bằng $0$ hoặc $1$.

Luật 0-1 không quyết định là giá trị nào. Luật mạnh thì quyết định được: năm 1909, Borel chỉ ra rằng hầu hết mọi số đều chuẩn tắc [@borel1909], bằng lập luận của P1, @cor:lln-frequency và @exr:lln-borel-normal. Do đó xác suất bằng $1$, vậy mà chưa ai biết $\sqrt 2$ hay $\pi$ có chuẩn tắc trong cơ số $2$ hay không. Luật 0-1 nói về hầu hết mọi dãy, và nó không nói gì về một số cho trước.

::: check chk:indep-uses
1. Biến cố $\{\sum_n \varepsilon_n / n \le 1\}$ có phải là một biến cố đuôi của các dấu không? Vì sao xác suất của nó nằm hẳn giữa $0$ và $1$?
2. Vì sao biến cố “điểm $0$ nằm trong một cụm mở vô hạn” không phải là một biến cố đuôi của các cạnh?
3. σ-đại số nào làm cho biến cố “$U$ chuẩn tắc trong cơ số $2$” là một biến cố đuôi: σ-đại số đuôi của các chữ số, hay σ-đại số đuôi của $U$ xem như một biến ngẫu nhiên?
:::
