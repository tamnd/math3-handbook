---
title: Họ bậc hai
source: content/N10-dynamical-systems/13-julia-sets/01-jul-quadratic.md
source_hash: "5ba2169f"
translator: agent
reviewed_by: ""
---

Mặt phẳng $\mathbb{R}^2$ là tập $\mathbb{C}$ các số phức $z = x + iy$, với môđun $|z| = \sqrt{x^2 + y^2}$ làm độ dài. Các quy tắc $|zw| = |z|\,|w|$ và $|z + w| \le |z| + |w|$ làm mọi việc trong mục này. Khoảng cách giữa $z$ và $w$ là $|z - w|$, nên các tập mở và tập đóng, các tập compact và các ánh xạ liên tục của $\mathbb{C}$ là những thứ tương ứng của $\mathbb{R}^2$. Ta viết $D_R = \{ z : |z| \le R \}$ cho đĩa đóng bán kính $R$ tâm $0$.

::: definition def:jul-quadratic-family (Họ bậc hai)
Với $c \in \mathbb{C}$, đặt $f_c(z) = z^2 + c$, một ánh xạ từ $\mathbb{C}$ vào chính nó. Các ánh xạ $f_c$ với $c \in \mathbb{C}$ tạo thành **họ bậc hai**. Khi $c$ cố định, ta viết $f$ thay cho $f_c$.
:::

Đạo hàm $f'(z) = 2z$ là một đa thức, được tính bằng cùng các quy tắc như với đa thức thực. Nó chỉ triệt tiêu tại $0$, điểm tới hạn của $f$, và giá trị tới hạn là $f(0) = c$. Mỗi điểm $w$ có các nghịch ảnh $\pm\sqrt{w - c}$. Chúng là hai điểm, trừ khi $w = c$, khi đó nghịch ảnh duy nhất là $0$. Vậy $f$ là hai đối một trừ tại điểm tới hạn, và điều này làm $0$ trở nên đặc biệt trong mọi thứ sau đây.

Vì sao chỉ xét $z^2 + c$? Mọi đa thức bậc hai đều hành xử như một trong các ánh xạ đó, sau khi dời và co giãn tọa độ.

::: proposition prop:jul-normal-form (Dạng chuẩn)
Cho $p(z) = \alpha z^2 + \beta z + \gamma$ với $\alpha \ne 0$. Có đúng một $c$ sao cho một ánh xạ afin $h(z) = az + b$ nào đó với $a \ne 0$ thỏa mãn $h \circ p = f_c \circ h$. Đó là $c = \alpha\gamma + \beta/2 - \beta^2/4$, với $a = \alpha$ và $b = \beta/2$.
:::

::: proof
Ta có $h(p(z)) = a\alpha z^2 + a\beta z + a\gamma + b$ và $f_c(h(z)) = a^2 z^2 + 2ab z + b^2 + c$. Hai biểu thức bằng nhau với mọi $z$ khi và chỉ khi $a\alpha = a^2$, $a\beta = 2ab$ và $a\gamma + b = b^2 + c$. Vì $a \ne 0$, điều này nghĩa là $a = \alpha$, $b = \beta/2$ và $c = \alpha\gamma + \beta/2 - \beta^2/4$. Vậy $c$ và $h$ là duy nhất.
:::

Ánh xạ $h$ là một phép liên hợp (@def:orb-conjugacy) từ $p$ tới $f_c$. Nó đưa quỹ đạo thành quỹ đạo, điểm bất động thành điểm bất động và quỹ đạo bị chặn thành quỹ đạo bị chặn. Hai ánh xạ $f_c$ và $f_{c'}$ với $c \ne c'$ không bao giờ liên hợp với nhau qua một ánh xạ afin, vì cả hai đều có dạng $p$, và $c$ là duy nhất.

## Bán kính thoát

Phần lớn các quỹ đạo của $f$ chạy ra vô cực, và chạy rất nhanh. Định lý tiếp theo cho biết một điểm phải ở xa đến đâu để điều đó chắc chắn xảy ra.

::: theorem thm:jul-escape (Sự thoát)
Đặt $R = \max(2, |c|)$.

1. Nếu $|z| > R$ thì $|f^n(z)| \ge (|z| - 1)^n |z|$ với mọi $n$, nên $|f^n(z)| \to \infty$.
2. Quỹ đạo của $z$ bị chặn khi và chỉ khi $|f^n(z)| \le R$ với mọi $n \ge 0$.
3. Tập các $z$ có quỹ đạo bị chặn là $\bigcap_{n \ge 0} f^{-n}(D_R)$. Tập này compact và khác rỗng, và các tập $f^{-n}(D_R)$ giảm dần theo $n$.
:::

::: proof
1. Cho $|z| > R$ và $k = |z| - 1$, nên $k > 1$. Vì $|c| \le R < |z|$,
$$ |f(z)| \ge |z|^2 - |c| \ge |z|^2 - |z| = k\,|z| > |z| . $$
Vậy $|f(z)| > R$ và $|f(z)| - 1 \ge k$. Bằng quy nạp, $|f^n(z)| \ge k^n |z|$.
2. Nếu $|f^n(z)| > R$ với một $n$ nào đó thì phần 1 áp dụng được cho $f^n(z)$ và quỹ đạo không bị chặn. Nếu $|f^n(z)| \le R$ với mọi $n$ thì quỹ đạo bị chặn.
3. Khẳng định đầu tiên phát biểu lại phần 2. Theo phần 1, $|z| > R$ kéo theo $|f(z)| > R$, nên $f^{-1}(D_R) \subseteq D_R$. Áp dụng $f^{-n}$ ta được $f^{-n-1}(D_R) \subseteq f^{-n}(D_R)$. Mỗi $f^{-n}(D_R)$ là đóng, vì $f^n$ liên tục, nên giao là một tập con đóng của $D_R$, tập này compact theo @thm:heine-borel. Giao khác rỗng: các nghiệm của $z^2 - z + c = 0$ là các điểm bất động của $f$, và quỹ đạo của chúng bị chặn.
:::

Số $R = \max(2, |c|)$ là **bán kính thoát** của $f_c$. Phần 1 nói nhiều hơn việc các quỹ đạo ở ngoài nó thì thoát. Môđun được nhân với ít nhất $|z| - 1$ ở mỗi bước, nên nó sớm tăng như một tháp các bình phương, như với $z \mapsto z^2$ trong @ex:orb-squaring.

::: example ex:jul-escape-i
Cho $c = i$, nên $R = 2$. Điểm $z = 1$ có quỹ đạo $1$, $1 + i$, $(1 + i)^2 + i = 3i$, và $|3i| > 2$. Vậy nó thoát ở bước $2$, và phần 1 áp dụng cho $3i$ cho $|f^{n+2}(1)| \ge 3 \cdot 2^n$. Điểm $z = 0$ có quỹ đạo $0$, $i$, $-1 + i$, $-i$, $-1 + i$, $\ldots$, quỹ đạo này không bao giờ rời khỏi $D_2$.
:::

## Tốc độ thoát

Sự tăng trưởng trong phần 1 gần với phép bình phương, và một giới hạn đo nó. Với $|z| \ge R$ ta có $|c/z^2| \le 1/|z| \le \frac12$, nên
$$ \bigl| \log |f(z)| - 2\log |z| \bigr| = \bigl| \log |1 + c/z^2| \bigr| \le \log 2 . $$
Nếu $|f^n(z)| \ge R$, chia cho $2^{n+1}$ và áp dụng điều này cho $f^n(z)$:
$$ \bigl| 2^{-n-1} \log |f^{n+1}(z)| - 2^{-n} \log |f^n(z)| \bigr| \le 2^{-n-1} \log 2 . $$
Các vế phải có tổng hữu hạn, nên giới hạn
$$ G_c(z) = \lim_{n \to \infty} 2^{-n} \log |f^n(z)| $$ {#eq:jul-escape-rate}
tồn tại với mọi $z$ có quỹ đạo rời khỏi $D_R$, và sự hội tụ là đều trên $|z| \ge R$. Đặt $G_c = 0$ trên các điểm có quỹ đạo bị chặn. Khi đó $G_c(f(z)) = 2G_c(z)$, và $G_c > 0$ đúng ở ngoài tập các quỹ đạo bị chặn. Với $|z| \ge R$, tổng cho $|G_c(z) - \log |z|| \le \log 2$, nên ở xa, $G_c$ là $\log |z|$ sai khác một sai số bị chặn. Các tập $\{ G_c \le t \}$ co lại về tập các quỹ đạo bị chặn khi $t \to 0$, và với $t$ lớn chúng gần với các đĩa bán kính $e^t$. Các hình của chương này vẽ các đường cong $|f^n(z)| = 2$. Khi $|c| \le 2$, cùng cận đó áp dụng cho $f^n(z)$ cho $0 \le G_c \le 2^{1-n} \log 2$ trên các đường cong này, nên chúng ôm sát tập các quỹ đạo bị chặn khi $n$ tăng.

## Tập Julia

::: definition def:jul-filled (Tập Julia đặc)
**Tập Julia đặc** của $f_c$ là tập $K_c$ các điểm $z$ có quỹ đạo $z, f_c(z), f_c^2(z), \ldots$ bị chặn.
:::

::: definition def:jul-julia (Tập Julia)
**Tập Julia** của $f_c$ là biên $J_c = \partial K_c$ (@def:tsp-boundary).
:::

Theo @thm:jul-escape, $K_c$ compact và khác rỗng. Vì $K_c$ đóng, $J_c = K_c \setminus \operatorname{int} K_c$ nằm trong $K_c$. Nó cũng khác rỗng. Nếu không, $K_c$ sẽ bằng phần trong của nó, và nó sẽ vừa mở vừa đóng. Nhưng nó không rỗng và cũng không phải toàn bộ $\mathbb{C}$, vì nó bị chặn, và $\mathbb{C}$ liên thông (@def:tcon-connected). Một điểm $z$ nằm trong $J_c$ khi và chỉ khi mọi đĩa tâm $z$ chứa cả những điểm có quỹ đạo bị chặn lẫn những điểm có quỹ đạo thoát. Vậy $J_c$ là nơi số phận của một quỹ đạo thay đổi dưới một thay đổi nhỏ nhất của điểm xuất phát.

Định lý cho ta thuật toán đứng sau phần lớn các hình vẽ tập Julia. Một điểm lưới được tính là thuộc $K_c$ nếu quỹ đạo của nó ở lại trong $D_R$ trong $n_{\max}$ bước. Nghĩa là hình vẽ cho thấy $f^{-n_{\max}}(D_R)$, tập chứa $K_c$ và co lại về nó khi $n_{\max}$ tăng.

::: algorithm alg:jul-escape (Thời gian thoát)
1. đầu vào: một tham số $c$, một điểm $z$ và một cận $n_{\max}$
2. $R \leftarrow \max(2, |c|)$
3. với $n = 1, 2, \ldots, n_{\max}$: $z \leftarrow z^2 + c$; nếu $|z| > R$ thì trả về $n$ và “thoát”
4. trả về $n_{\max}$ và “ở lại”
:::

Theo @thm:jul-escape, câu trả lời “thoát” luôn đúng, còn câu trả lời “ở lại” chỉ là một phỏng đoán. Hàm `Escape` của gói Go `julia` làm theo thuật toán, so sánh $|z|^2$ với $R^2$ để tiết kiệm một phép khai căn. Hàm `Grid` chạy nó trên một lưới, và các phép kiểm thử của nó kiểm tra đường tròn và đoạn thẳng của mục sau.

```go file=examples/N10/julia/julia.go region=escape
R2 := Radius(c) * Radius(c)
for n := 1; n <= nmax; n++ {
    z = z*z + c
    if real(z)*real(z)+imag(z)*imag(z) > R2 {
        return n, true
    }
}
return nmax, false
```

@fig:jul-escape cho thấy các miền $f^{-n}(D_2)$ với $c = -0.75 + 0.1i$. Mỗi bước mới của thời gian thoát cắt đi một lớp, và các miền co lại về $K_c$.

::: figure fig:jul-escape {fig=n10-jul-escape panels=1 width=1.0}
Các miền $f^{-n}(D_2) = \{ z : |f^n(z)| \le 2 \}$ với $c = -0.75 + 0.1i$ và $n = 0, 1, 2, 3, 5, 10, 30$, tối hơn khi $n$ lớn hơn; miền đầu tiên là đĩa $D_2$. Chúng lồng nhau, và $K_c$ là giao của chúng.
:::

::: pitfall pit:jul-grid
Miền tối nhất trong @fig:jul-escape trông như một chuỗi các đốm liên thông. Thế nhưng quỹ đạo của $0$ với $c$ này rời khỏi $D_2$ ở bước $33$, nên $c$ nằm ngoài tập Mandelbrot của @sec:jul-mandelbrot. Theo @thm:jul-dichotomy, khi đó tập $K_c$ là một tập Cantor hoàn toàn không có phần trong. Các miền $f^{-n}(D_2)$ vẫn liên thông cho tới khoảng $n = 33$ rồi đứt ở những chỗ thắt mảnh hơn nhiều so với một ô lưới. Một hình vẽ của $f^{-n}(D_R)$ không thể phân biệt một tập liên thông với một đám bụi nằm sát nó.
:::

::: check chk:jul-quadratic
1. Hãy đưa $p(z) = 2z^2 + 4z + 1$ về dạng $z^2 + c$.
2. Hãy tìm bán kính thoát với $c = -3$. Chứng minh rằng $z = 2.5$ thoát còn $z = 2$ thì không, dù cả hai đều nằm trong $D_R$.
3. Chứng minh rằng $K_c$ đối xứng qua $0$, tức là $-K_c = K_c$.
:::
