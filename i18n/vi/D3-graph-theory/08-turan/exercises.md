---
title: "Bài tập"
source: content/D3-graph-theory/08-turan/exercises.md
source_hash: "fcee7023"
translator: agent
reviewed_by: ""
---

::: exercise exr:tur-small {level=1 compute=true}
Tính $t_r(n)$ với $2 \le r \le 4$ và $1 \le n \le 8$. Kiểm tra bảng của bạn bằng `TuranEdges` trong `examples/D3/extremal`.
:::

::: exercise exr:tur-saturated {level=1}
Cho $n \ge r$. Chứng minh rằng thêm một cạnh bất kỳ vào $T_r(n)$ sẽ tạo ra một $K_{r+1}$.
:::

::: exercise exr:tur-path-caro-wei {level=1 compute=true}
Tính chặn Caro-Wei của đường đi $P_n$ có $n \ge 2$ đỉnh, và so sánh nó với $\alpha(P_n)$. Kiểm tra chặn bằng `CaroWeiBound` với $n = 8$.
:::

::: exercise exr:tur-triangle-count {level=2}
Cho $n$ chẵn. Thêm một cạnh vào $K_{n/2, n/2}$. Chứng minh rằng đồ thị mới có đúng $n/2$ tam giác, và so sánh với @prop:tur-triangle-count.
:::

::: exercise exr:tur-path-p4 {level=2}
Tìm $\operatorname{ex}(n, P_4)$ cho đường đi $P_4$ có bốn đỉnh và $n \ge 3$. Mô tả các đồ thị cực trị.
:::

::: exercise exr:tur-mantel-cs {level=2}
Cho $G$ không có tam giác và có $n^2/4$ cạnh, với $n$ chẵn. Dùng các trường hợp đẳng thức của @eq:tur-cs-degrees và của $\deg u + \deg v \le n$ để chứng minh rằng $G$ là $\frac{n}{2}$-chính quy và $G = K_{n/2, n/2}$.
:::

::: exercise exr:tur-caro-wei-equality {level=2}
Chứng minh rằng đẳng thức xảy ra trong @thm:tur-caro-wei khi và chỉ khi $G$ là hợp của các đồ thị đầy đủ không có đỉnh chung.
:::

::: exercise exr:tur-turan-unique {level=3}
Chứng minh @thm:tur-turan-unique bằng quy nạp theo $n$. Hãy theo dõi các trường hợp đẳng thức trong chứng minh của @thm:tur-turan.
:::

::: exercise exr:tur-motzkin-straus {level=3}
Chứng minh cận trên của @thm:tur-motzkin-straus. Lấy một điểm cực đại $x$ của $f$ trên $\Delta$ có ít thành phần khác không nhất. Chứng minh rằng giá của nó là một clique, bằng cách dời khối lượng giữa hai đỉnh không kề nhau của giá. Sau đó dùng Cauchy-Schwarz trên giá.
:::

::: exercise exr:tur-odd-girth {level=3}
Cho $k \ge 2$, và cho $G$ là một đồ thị trên $n$ đỉnh không có chu trình lẻ nào có độ dài nhỏ hơn $2k + 1$. Chứng minh rằng $\delta(G) > \frac{2n}{2k + 1}$ buộc $G$ là đồ thị hai phía. Chứng minh rằng đồ thị thổi phồng của $C_{2k+1}$ làm cho cận này là chặt.
:::

::: exercise exr:tur-polarity {level=3}
Chứng minh phần 1 của @thm:tur-polarity. Chứng minh rằng các vectơ $z$ với $x \cdot z = 0$ tạo thành $p + 1$ điểm, và đếm các điểm tuyệt đối bằng cách đếm các nghiệm của $x_1^2 + x_2^2 + x_3^2 = 0$. Bạn có thể dùng điều phương trình này có $p^2$ nghiệm trong $\mathbb{F}_p^3$.
:::

::: exercise exr:tur-reiman {level=3}
Cho $G$ có $n$ đỉnh, $m$ cạnh và không có $C_4$. Chứng minh rằng $\sum_v \binom{\deg v}{2} \le \binom{n}{2}$, và suy ra $m \le \frac{n}{4}\left(1 + \sqrt{4n - 3}\right)$. So sánh với $\operatorname{ER}_p$.
:::

::: exercise exr:tur-erdos-stone-paper {level=4}
Đọc bài báo của Erdős và Stone [@erdosstone1946]. Phát biểu kích thước các phần mà chứng minh của họ tìm được như một hàm của $n$, và giải thích vì sao nó tăng.
:::

::: exercise exr:tur-andrasfai-paper {level=4}
Đọc bài báo của Andrásfai, Erdős và Sós [@andrasfai1974]. Phát biểu định lý của họ cho $K_{r+1}$, và mô tả các đồ thị cho thấy cận là chặt.
:::

::: exercise exr:tur-motzkin-straus-paper {level=4}
Đọc bài báo của Motzkin và Straus [@motzkin1965]. So sánh chứng minh của họ với chứng minh của @exr:tur-motzkin-straus, và tìm xem họ nói gì về các điểm mà tại đó giá trị lớn nhất đạt được.
:::

::: exercise exr:tur-kst-paper {level=4}
Đọc bài báo của Kővári, Sós và Turán [@kovari1954]. Phát biểu cận của họ về số các số 1 trong một ma trận $m \times n$ gồm các số 0 và 1 không có khối $s \times t$ nào toàn số 1, và suy ra @thm:tur-kst từ cận đó.
:::
