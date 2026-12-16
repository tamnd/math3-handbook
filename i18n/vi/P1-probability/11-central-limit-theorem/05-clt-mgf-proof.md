---
title: Một chứng minh bằng hàm sinh mômen
source: content/P1-probability/11-central-limit-theorem/05-clt-mgf-proof.md
source_hash: "98348b7a"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể chứng minh định lý giới hạn trung tâm cho mọi phân phối có hàm sinh mômen. Chứng minh ngắn, vì phần việc nằm trong định lý liên tục và trong định lý Taylor. Ý tưởng của nó như sau. Gần 0, mọi hàm sinh mômen của một biến có kỳ vọng 0 và phương sai 1 trông giống $1 + \frac{t^2}{2}$. Lũy thừa bậc $n$ của $1 + \frac{t^2}{2n}$ tiến về $e^{t^2/2}$, là hàm sinh mômen của phân phối chuẩn tắc. Mọi đặc điểm khác của phân phối biến mất trong giới hạn.

::: theorem thm:clt-mgf (Định lý giới hạn trung tâm, dạng hàm sinh mômen)
Cho $X_1, X_2, \ldots$ là i.i.d. với kỳ vọng $\mu$ và phương sai $\sigma^2 > 0$, và giả sử $M_{X_1}(t)$ hữu hạn với $|t| < t_0$, với một $t_0 > 0$ nào đó. Đặt $Z_n = \frac{S_n - n\mu}{\sigma\sqrt n}$. Khi đó $Z_n \xrightarrow{d} Z$ với $Z$ chuẩn tắc, và
$$ \sup_{x \in \mathbb{R}} \big| \mathbb{P}(Z_n \le x) - \Phi(x) \big| \to 0 . $$
:::

::: proof
Đặt $Y_i = \frac{X_i - \mu}{\sigma}$. Các $Y_i$ là i.i.d. với $\mathbb{E}[Y_i] = 0$ và $\mathbb{E}[Y_i^2] = 1$, và $Z_n = \frac{1}{\sqrt n}(Y_1 + \cdots + Y_n)$. Hàm sinh mômen của chúng $M_Y(s) = e^{-s\mu/\sigma} M_{X_1}(\frac{s}{\sigma})$ hữu hạn với $|s| < s_0 = \sigma t_0$.

Bước 1: hàm sinh mômen gần 0. Theo @thm:mgf-moments, $M_Y$ có đạo hàm mọi cấp trên $(-s_0, s_0)$, với $M_Y(0) = 1$, $M_Y'(0) = \mathbb{E}[Y] = 0$ và $M_Y''(0) = \mathbb{E}[Y^2] = 1$. Định lý Taylor với phần dư Peano (@thm:taylor-peano), cấp 2, cho
$$ M_Y(s) = 1 + \frac{s^2}{2} + \rho(s) s^2 , \qquad \rho(s) \to 0 \text{ khi } s \to 0 . $$ {#eq:clt-mgf-taylor}

Bước 2: hàm sinh mômen của $Z_n$. Các $Y_i$ độc lập, nên theo @thm:mgf-sum-independent,
$$ M_{Z_n}(t) = \mathbb{E}\big[e^{(t/\sqrt n)(Y_1 + \cdots + Y_n)}\big] = M_Y\Big(\frac{t}{\sqrt n}\Big)^n \quad \text{với } |t| < s_0 . $$

Bước 3: giới hạn. Cố định $t$ với $|t| < s_0$. Theo @eq:clt-mgf-taylor với $s = \frac{t}{\sqrt n}$,
$$ M_Y\Big(\frac{t}{\sqrt n}\Big) = 1 + \frac{c_n}{n} , \qquad c_n = \frac{t^2}{2} + t^2 \rho\Big(\frac{t}{\sqrt n}\Big) . $$
Vì $\frac{t}{\sqrt n} \to 0$, ta có $c_n \to \frac{t^2}{2}$. Theo @lem:clt-exp-limit, $M_{Z_n}(t) \to e^{t^2/2}$.

Bước 4: kết luận. Theo @prop:mgf-normal, $e^{t^2/2}$ là hàm sinh mômen của phân phối chuẩn tắc. Định lý liên tục (@thm:mgf-continuity) cho $Z_n \xrightarrow{d} Z$. Giới hạn $\Phi$ liên tục, nên sự hội tụ đúng tại mọi $x$, và định lý Pólya (@prop:clt-polya) làm cho nó đều.
:::

::: lean thm:clt-mgf
:::

Chứng minh chỉ dùng $M_Y'(0) = 0$ và $M_Y''(0) = 1$, nên nó chỉ dùng kỳ vọng và phương sai. Đây là lý do giới hạn như nhau với mọi phân phối. Sự tồn tại của hàm sinh mômen là một điều kiện kỹ thuật, và @sec:clt-general loại bỏ nó.

## Quan sát giới hạn

@fig:clt-mgf-taylor cho thấy bước 3 với hai phân phối. Với một dấu cân đối $Y = \pm 1$, hàm sinh mômen là $M_Y(s) = \cosh s$, và $\ln M_{Z_n}(t) = n \ln\cosh\frac{t}{\sqrt n}$. Với một biến mũ có kỳ vọng 1, $Y = X - 1$ có hàm sinh mômen $\frac{e^{-s}}{1 - s}$ với $s < 1$, và $\ln M_{Z_n}(t) = -t\sqrt n - n\ln\big(1 - \frac{t}{\sqrt n}\big)$ với $t < \sqrt n$.

::: figure fig:clt-mgf-taylor {fig=p1-mgf-taylor width=1}
Lôgarit của hàm sinh mômen của $Z_n$, cùng giới hạn $\frac{t^2}{2}$ (nét đứt). (a) Các dấu cân đối, $n = 1, 4, 16$; tại $t = 2$ các giá trị là $1.325$, $1.735$ và $1.922$, so với giới hạn 2. (b) Các biến mũ có kỳ vọng 1, $n = 4, 16, 64$; tại $t = 1.5$ các giá trị là $2.545$, $1.520$ và $1.289$, so với $1.125$. Các đường cong của (b) dừng tại $t = \sqrt n$, nơi hàm sinh mômen trở thành vô hạn.
:::

Các đường cong của (a) nằm dưới giới hạn, và các đường cong của (b) nằm trên nó. Các số hạng tiếp theo của khai triển giải thích cả hai. Khai triển lôgarit của $M_Y$ thêm một bậc. Với $\mathbb{E}[Y^3] = \gamma$,
$$ \ln M_Y(s) = \frac{s^2}{2} + \frac{\gamma s^3}{6} + O(s^4) , \qquad \ln M_{Z_n}(t) = n \ln M_Y\Big(\frac{t}{\sqrt n}\Big) = \frac{t^2}{2} + \frac{\gamma t^3}{6\sqrt n} + O\Big(\frac{t^4}{n}\Big) . $$
Với dấu, $\gamma = 0$, và hiệu chỉnh đầu tiên là $-\frac{t^4}{12n}$, có bậc $\frac1n$. Với phân phối mũ, $\gamma = 2$, và hiệu chỉnh $\frac{t^3}{3\sqrt n}$ có bậc $\frac{1}{\sqrt n}$. Tại $t = 1.5$ và $n = 64$, nó bằng $0.14$, và chênh lệch trong hình là $0.16$. Độ lệch $\frac{\gamma}{\sqrt n}$ của @sec:clt-statement lại xuất hiện, như số hạng thứ hai của một khai triển.

::: example ex:clt-mgf-uniform (Tổng các biến đều)
Cho $U$ có phân phối đều trên $[-1, 1]$, với kỳ vọng 0 và phương sai $\frac13$. Khi đó $Y = \sqrt3 \, U$ có phương sai 1 và hàm sinh mômen
$$ M_Y(s) = \frac{\sinh(\sqrt3 s)}{\sqrt3 s} = 1 + \frac{s^2}{2} + \frac{3s^4}{40} + \cdots . $$
Vậy $\ln M_{Z_n}(t) = n\ln M_Y(\frac{t}{\sqrt n}) = \frac{t^2}{2} - \frac{t^4}{20 n} + \cdots$, vì $\ln(1 + y) = y - \frac{y^2}{2} + \cdots$ và $\frac{3}{40} - \frac{1}{8} = -\frac{1}{20}$. Phân phối đối xứng, nên sai số có bậc $\frac1n$. Tổng của 12 biến đều trên $[0, 1]$, trừ đi 6, có kỳ vọng 0 và phương sai 1. Các chương trình máy tính cũ dùng nó để sinh các biến chuẩn, và Chương 13 cho các phương pháp tốt hơn.
:::

::: check chk:clt-mgf-proof
1. Chứng minh dùng việc các $X_i$ độc lập ở đâu? Nó dùng việc chúng có cùng phân phối ở đâu?
2. Cho $Y = \pm 1$ với các xác suất $\frac12$. Chứng minh rằng $\cosh(\frac{t}{\sqrt n})^n \to e^{t^2/2}$ trực tiếp từ chuỗi của $\cosh$.
3. Trong bước 3, vì sao cần $\rho(s) \to 0$, chứ không chỉ $\rho$ bị chặn?
:::
