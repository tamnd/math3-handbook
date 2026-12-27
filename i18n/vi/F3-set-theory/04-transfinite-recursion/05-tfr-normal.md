---
title: Hàm chuẩn tắc và điểm bất động
source: content/F3-set-theory/04-transfinite-recursion/05-tfr-normal.md
source_hash: "02a2a662"
translator: agent
reviewed_by: ""
---

Nhiều hàm trên các số thứ tự được định nghĩa bằng đệ quy có hai tính chất: chúng tăng ngặt, và tại một giới hạn chúng lấy cận trên nhỏ nhất của các giá trị trước đó. Những hàm như thế có điểm bất động, và các điểm bất động xuất hiện lại nhiều lần trong phần còn lại của cuốn sách. Các số $\varepsilon$ của Chương 5 là các điểm bất động của $\alpha \mapsto \omega^\alpha$, và trong Chương 9 các điểm bất động của một hàm chuẩn tắc cho các tập đóng không bị chặn.

## Hàm chuẩn tắc

::: definition def:tfr-normal (Hàm chuẩn tắc)
Một hàm lớp $f$ từ các số thứ tự vào các số thứ tự là một **hàm chuẩn tắc** nếu

1. nó tăng ngặt: $\alpha < \beta$ kéo theo $f(\alpha) < f(\beta)$;
2. nó liên tục: $f(\lambda) = \sup_{\beta < \lambda} f(\beta)$ với mọi số thứ tự giới hạn $\lambda$.
:::

::: lean def:tfr-normal
:::

Từ “liên tục” có lý do của nó: trong tôpô thứ tự trên các số thứ tự, điều kiện 2 là tính liên tục theo nghĩa thông thường. @fig:tfr-normal vẽ một mô phỏng của một hàm chuẩn tắc trên đường thẳng thực: một đồ thị tăng không có bước nhảy, nằm trên hoặc phía trên đường chéo.

::: figure fig:tfr-normal {fig=f3-tfr-normal width=0.6}
Một mô phỏng của một hàm chuẩn tắc $f$, vẽ trên đường thẳng thực. Đồ thị của nó, tô màu, đi lên và không có bước nhảy. Theo @ex:tfr-increasing nó nằm trên hoặc phía trên đường chéo $y = \alpha$. Nó chạm đường chéo tại các điểm bất động, nơi $f(\beta) = \beta$.
:::

::: example ex:tfr-normal-examples (Chuẩn tắc hay không)
1. Với mỗi số thứ tự $\gamma$, ánh xạ $\alpha \mapsto \gamma + \alpha$ của @ex:tfr-ordinal-sum là chuẩn tắc. Nó liên tục theo quy tắc giới hạn. Nó tăng ngặt theo @prop:tfr-induction-three trên $\beta$. Mệnh đề $\gamma + \alpha < \gamma + \beta$ với mọi $\alpha < \beta$ đúng tại $0$. Nó truyền sang $\beta + 1$ vì $\gamma + \beta < (\gamma + \beta) + 1$, và nó truyền sang một giới hạn $\lambda$ vì mỗi $\alpha < \lambda$ có $\alpha + 1 < \lambda$ và $\gamma + \alpha < \gamma + (\alpha + 1) \le \gamma + \lambda$.
2. Ánh xạ kế tiếp $\alpha \mapsto \alpha + 1$ tăng ngặt nhưng không chuẩn tắc. Tại giới hạn $\omega$, $\sup_{n < \omega} (n + 1) = \omega$, trong khi giá trị tại $\omega$ là $\omega + 1$.
3. Ánh xạ đồng nhất $\alpha \mapsto \alpha$ là chuẩn tắc, và mọi số thứ tự đều là điểm bất động.
:::

Theo @ex:tfr-increasing, một hàm chuẩn tắc $f$ có $\alpha \le f(\alpha)$ với mọi $\alpha$. Một điểm bất động là một số thứ tự $\beta$ với $f(\beta) = \beta$, nơi đồ thị gặp đường chéo.

## Định lý điểm bất động

::: theorem thm:tfr-fixed-point (Điểm bất động của hàm chuẩn tắc)
Cho $f$ là một hàm chuẩn tắc và $\alpha$ là một số thứ tự.

1. Số thứ tự $\beta = \sup_{n < \omega} f^n(\alpha)$ là một điểm bất động của $f$, và nó là điểm bất động nhỏ nhất $\ge \alpha$.
2. Cận trên nhỏ nhất của một tập khác rỗng các điểm bất động của $f$ là một điểm bất động.

Vậy các điểm bất động của $f$ tạo thành một lớp không có cận trên, và lớp này đóng với cận trên nhỏ nhất của các tập.
:::

::: lean thm:tfr-fixed-point
:::

Sau đây là ý tưởng chứng minh phần 1, và @fig:tfr-fixed-point-chain vẽ nó. Các lần lặp $\alpha \le f(\alpha) \le f^2(\alpha) \le \dots$ tăng dần, theo @ex:tfr-increasing. Nếu hai lần lặp bằng nhau, chẳng hạn $f^{n+1}(\alpha) = f^n(\alpha)$, thì $f^n(\alpha)$ là một điểm bất động, và dãy dừng ở đó. Nếu không, các lần lặp tăng ngặt, và cận trên nhỏ nhất $\beta$ của chúng là một giới hạn. Khi đó tính liên tục cho
$$ f(\beta) = \sup_{\gamma < \beta} f(\gamma) = \sup_{n < \omega} f(f^n(\alpha)) = \sup_{n < \omega} f^{n+1}(\alpha) = \beta . $$
Đẳng thức ở giữa đúng vì mỗi $\gamma < \beta$ nằm dưới một $f^n(\alpha)$ nào đó. Trong @exr:tfr-fixed-point-proof bạn kiểm tra các chi tiết, chứng minh rằng $\beta$ là điểm bất động nhỏ nhất lớn hơn hoặc bằng $\alpha$, và chứng minh phần 2.

::: figure fig:tfr-fixed-point-chain {fig=f3-tfr-fixed-point-chain width=0.62}
Các lần lặp $\alpha$, $f(\alpha)$, $f(f(\alpha))$ và tiếp theo, vẽ thành một cầu thang giữa đồ thị của $f$ và đường chéo, trong một mô phỏng trên đường thẳng thực. Các lần lặp đi lên và dồn về cận trên nhỏ nhất $\beta$ của chúng, nơi đồ thị gặp đường chéo: $f(\beta) = \beta$.
:::

Phần 2 của định lý cần cận trên nhỏ nhất của một tập các điểm bất động. Các điểm bất động không tạo thành một tập: theo phần 1, trên mỗi số thứ tự có một điểm bất động, nên theo @prop:wo-bounded chúng tạo thành một lớp thực sự.

## Điểm bất động đầu tiên của $\alpha \mapsto \omega + \alpha$

Đặt $f(\alpha) = \omega + \alpha$, một hàm chuẩn tắc theo @ex:tfr-normal-examples. Điểm bất động nhỏ nhất của nó là $\beta = \sup_n f^n(0)$, theo @thm:tfr-fixed-point. Các lần lặp là
$$ 0 , \quad \omega , \quad \omega + \omega = \omega \cdot 2 , \quad \omega + \omega \cdot 2 = \omega \cdot 3 , \quad \dots $$
Ở đây $\omega \cdot k$ là kiểu thứ tự của $k$ bản sao của $\omega$, bản này sau bản kia, như trong Chương 3, và $\omega + \omega \cdot k = \omega \cdot (k + 1)$ là thêm một bản sao ở phía trước. Vậy $\beta = \sup_k \omega \cdot k$. Trong hình mặt phẳng @fig:wo-lex-plane, $\omega \cdot k$ là tập các điểm của $k$ hàng đầu tiên, và cận trên nhỏ nhất là toàn bộ $\omega \times \omega$ với thứ tự từ điển, tức là số thứ tự $\omega^2$.

Vậy số thứ tự nhỏ nhất với $\omega + \beta = \beta$ là $\beta = \omega^2$. Không có số thứ tự nhỏ hơn nào là điểm bất động. Cho $\gamma < \omega^2$, và gọi $k$ là số nhỏ nhất với $\gamma < \omega \cdot (k + 1)$. Khi đó $\omega \cdot k \le \gamma$, và vì $f$ tăng, $f(\gamma) \ge f(\omega \cdot k) = \omega \cdot (k + 1) > \gamma$. Với số học của Chương 5 bạn có thể chứng tỏ rằng các điểm bất động của $f$ đúng là các số thứ tự $\beta \ge \omega^2$.

::: check chk:tfr-normal
1. $\alpha \mapsto \alpha + 2$ có chuẩn tắc không? Ánh xạ với $f(\alpha) = \alpha$ khi $\alpha < \omega$ và $f(\alpha) = \alpha + 1$ khi $\alpha \ge \omega$ có chuẩn tắc không?
2. Với $f(\alpha) = \omega + \alpha$, tính các lần lặp $f^n(1)$ với $n \le 3$. Cận trên nhỏ nhất của chúng là gì?
3. Vì sao $\beta = \sup_n f^n(\alpha)$ là một số thứ tự giới hạn khi các lần lặp tăng ngặt?
:::
