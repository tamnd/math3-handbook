---
title: "Bốn cách nói cùng một điều"
source: content/P8-high-dimensional-probability/01-sub-gaussian/02-sgv-psi2.md
source_hash: "6e066c6d"
translator: agent
reviewed_by: ""
---

Có thể mô tả một đuôi nhẹ bằng chính đuôi đó, bằng mức tăng của các mômen, bằng kỳ vọng của $\exp(X^2/s^2)$ và, nếu kỳ vọng của biến bằng 0, bằng hàm sinh mômen. Đuôi được dùng trong cận hợp, các mômen đo độ lớn của một tổng, và hàm sinh mômen biến một tổng thành một tích. Bốn mô tả này nói cùng một điều, sai khác các hằng số mà chúng tôi sẽ viết ra.

Ta lấy mô tả thứ ba làm định nghĩa, vì nó cho một chuẩn.

::: definition def:sgv-psi2 (Chuẩn dưới Gauss) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $X$ là một biến ngẫu nhiên thực. **Chuẩn dưới Gauss** của $X$ là
$$ \lVert X \rVert_{\psi_2} = \inf\Big\{ s > 0 : \mathbb{E}\exp\Big(\frac{X^2}{s^2}\Big) \le 2 \Big\} , $$
với giá trị $\infty$ nếu không có $s$ nào như vậy. Ta gọi $X$ là dưới Gauss nếu $\lVert X \rVert_{\psi_2} < \infty$.
:::

Chỉ số chỉ hàm $\psi_2(x) = e^{x^2} - 1$, vì điều kiện nói rằng $\mathbb{E}\,\psi_2(|X|/s) \le 1$. Số 2 là một quy ước. Mọi số khác lớn hơn 1 cho một chuẩn chỉ sai khác không quá một nhân tử hằng số.

Cận dưới đúng đạt được khi nó dương và hữu hạn. Đặt $K = \lVert X \rVert_{\psi_2}$ và cho $s$ giảm về $K$. Khi đó $\exp(X^2/s^2)$ tăng đến $\exp(X^2/K^2)$, nên theo định lý hội tụ đơn điệu (@thm:mct-monotone) ta có
$$ \mathbb{E}\exp\Big(\frac{X^2}{K^2}\Big) \le 2 . $$ {#eq:sgv-attained}
Nếu $\lVert X \rVert_{\psi_2} = 0$ thì bất đẳng thức Markov cho $\mathbb{P}(|X| \ge t) \le 2e^{-t^2/s^2}$ với mọi $s > 0$, nên $X = 0$ hầu chắc chắn.

Chúng tôi dùng một quy tắc cho các hằng số. Nếu hằng số là một số ngắn gọn thì định lý nêu rõ số đó. Nếu không, chúng tôi viết $C$ cho một hằng số tuyệt đối lớn và $c$ cho một hằng số tuyệt đối nhỏ. Một hằng số như vậy có thể thay đổi từ dòng này sang dòng khác, và không bao giờ phụ thuộc vào phân phối của các biến hay vào số các biến. Nếu hằng số phụ thuộc vào một đại lượng nào đó thì chúng tôi nói rõ đại lượng ấy.

::: theorem thm:sgv-equivalence (Bốn mô tả của một đuôi dưới Gauss) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $X$ là một biến ngẫu nhiên. Với $K > 0$, xét các phát biểu

1. $\mathbb{P}(|X| \ge t) \le 2e^{-t^2/K^2}$ với mọi $t \ge 0$;
2. $\lVert X \rVert_{L^p} \le K\sqrt{p}$ với mọi số thực $p \ge 1$;
3. $\mathbb{E}\exp(X^2/K^2) \le 2$, tức là $\lVert X \rVert_{\psi_2} \le K$;
4. $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ với mọi $\lambda \in \mathbb{R}$.

Nếu một trong ba phát biểu đầu đúng với $K$ thì phát biểu tiếp theo đúng với một bội hằng số của $K$: (3) kéo theo (1) với $K$, (1) kéo theo (2) với $\sqrt{2}\,K$, và (2) kéo theo (3) với $2\sqrt{e}\,K$. Ngoài ra, (1) kéo theo (3) với $\sqrt{3}\,K$. Nếu $\mathbb{E}[X] = 0$ thì (3) kéo theo (4) với $K$. Nếu (4) đúng với $K$ thì $\mathbb{E}[X] = 0$, đồng thời (1) đúng với $2K$ và (3) đúng với $\frac{4}{\sqrt{3}}K$.
:::

Chứng minh đi theo vòng (3), (1), (2), (3), rồi nối (4) với (3). Trong bước từ (3) đến (4), bất đẳng thức $e^x \le x + e^{x^2}$ cho thấy vì sao kỳ vọng phải bằng 0.

::: proof
(3) kéo theo (1). Áp dụng bất đẳng thức Markov cho $\exp(X^2/K^2)$, ta được $\mathbb{P}(|X| \ge t) \le e^{-t^2/K^2}\,\mathbb{E}\exp(X^2/K^2) \le 2e^{-t^2/K^2}$.

(1) kéo theo (2). Hãy lấy tích phân của đuôi, như @exr:sgv-tails-moments yêu cầu. Kết quả là $\mathbb{E}|X|^p \le 2\,\Gamma(\frac{p}{2} + 1)\,K^p$, và số này không vượt quá $(K\sqrt{p})^p$ khi $p \ge 2$. Với $1 \le p < 2$ ta có $\lVert X \rVert_{L^p} \le \lVert X \rVert_{L^2} \le K\sqrt{2} \le K\sqrt{2p}$.

(2) kéo theo (3). Đặt $s = 2\sqrt{e}\,K$. Các số hạng của chuỗi mũ không âm, nên có thể đổi thứ tự lấy tổng và lấy kỳ vọng (@thm:mct-monotone). Dùng (2) cho các số mũ $2k$ và dùng $k! \ge (k/e)^k$, ta được
$$ \begin{aligned} \mathbb{E}\exp\Big(\frac{X^2}{s^2}\Big) &= 1 + \sum_{k \ge 1} \frac{\mathbb{E}[X^{2k}]}{k!\,s^{2k}} \\ &\le 1 + \sum_{k \ge 1} \Big(\frac{e}{k}\Big)^k \Big(\frac{2kK^2}{s^2}\Big)^k = 1 + \sum_{k \ge 1} \Big(\frac{2eK^2}{s^2}\Big)^k = 1 + \sum_{k \ge 1} 2^{-k} = 2 . \end{aligned} $$

(1) kéo theo (3). Cho $s > K$. Vì $e^{x^2/s^2} = 1 + \int_0^{|x|} \frac{2u}{s^2}\,e^{u^2/s^2}\,du$, định lý Tonelli (@thm:fub-tonelli) cho
$$ \mathbb{E}\exp\Big(\frac{X^2}{s^2}\Big) = 1 + \int_0^\infty \frac{2u}{s^2}\,e^{u^2/s^2}\,\mathbb{P}(|X| \ge u)\,du \le 1 + \int_0^\infty \frac{4u}{s^2}\,e^{-u^2(1/K^2 - 1/s^2)}\,du = 1 + \frac{2K^2}{s^2 - K^2} . $$
Với $s = \sqrt{3}\,K$ vế phải bằng 2.

(3) kéo theo (4) nếu $\mathbb{E}[X] = 0$. Trước hết ta chứng tỏ $e^x \le x + e^{x^2}$ với mọi số thực $x$. Khi $|x| \le 1$, chuỗi mũ cho $e^x - 1 - x \le x^2 \sum_{k \ge 2} \frac{1}{k!} \le x^2 \le e^{x^2} - 1$. Khi $x > 1$ ta có $e^x \le e^{x^2}$. Khi $x < -1$ ta có $x + e^{x^2} \ge x + 1 + x^2 > 1 > e^x$.

Xét $|\lambda| K \le 1$. Hàm $u \mapsto u^{\lambda^2K^2}$ lõm trên $(0, \infty)$, nên bất đẳng thức Jensen (@prop:lsp-jensen) cho
$$ \mathbb{E}[e^{\lambda X}] \le \lambda\,\mathbb{E}[X] + \mathbb{E}\big[e^{\lambda^2X^2}\big] = \mathbb{E}\Big[\big(e^{X^2/K^2}\big)^{\lambda^2K^2}\Big] \le 2^{\lambda^2K^2} \le e^{K^2\lambda^2} . $$
Xét $|\lambda| K > 1$. Khi đó $\lambda X = (\lambda K)(X/K) \le \frac{1}{2}\lambda^2K^2 + \frac{1}{2}X^2/K^2$. Lại theo bất đẳng thức Jensen, $\mathbb{E}\exp(\frac{1}{2}X^2/K^2) \le \sqrt{2} \le e^{1/2} \le e^{\lambda^2K^2/2}$. Kết hợp lại, $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$.

(4) kéo theo kỳ vọng bằng 0. Vì $e^{|X|} \le e^X + e^{-X}$, biến $X$ khả tích. Từ $1 + \lambda X \le e^{\lambda X}$ ta được $1 + \lambda\,\mathbb{E}[X] \le e^{K^2\lambda^2}$. Trừ 1, chia cho $\lambda$, rồi cho $\lambda$ tiến tới 0 từ bên phải và từ bên trái. Ta được $\mathbb{E}[X] \le 0$ và $\mathbb{E}[X] \ge 0$.

(4) kéo theo (1). Theo cận Chernoff (@thm:chernoff-bound), $\mathbb{P}(X \ge t) \le e^{K^2\lambda^2 - \lambda t}$ với $\lambda \ge 0$. Lựa chọn tốt nhất $\lambda = t/(2K^2)$ cho $e^{-t^2/(4K^2)}$. Điều tương tự đúng với $-X$, và hai đuôi cộng lại cho (1) với $2K$.

(4) kéo theo (3). Cho $g$ là một biến Gauss chuẩn tắc độc lập với $X$, nếu cần thì trên một không gian xác suất lớn hơn. Với $x$ cố định ta có $\mathbb{E}[e^{axg}] = e^{a^2x^2/2}$. Vậy nhờ định lý Tonelli, ta có thể tính $\mathbb{E}[e^{aXg}]$ theo hai thứ tự:
$$ \mathbb{E}\big[e^{a^2X^2/2}\big] = \mathbb{E}\big[e^{aXg}\big] \le \mathbb{E}\big[e^{K^2a^2g^2}\big] = (1 - 2K^2a^2)^{-1/2} \qquad (2K^2a^2 < 1) . $$
Ở đây $\mathbb{E}[e^{bg^2}] = \frac{1}{\sqrt{2\pi}}\int e^{-(1 - 2b)x^2/2}\,dx = (1 - 2b)^{-1/2}$ với $b < \frac{1}{2}$. Chọn $a^2 = 3/(8K^2)$. Khi đó vế phải là $(1/4)^{-1/2} = 2$, và vế trái là $\mathbb{E}\exp(X^2/s^2)$ với $s^2 = 2/a^2 = \frac{16}{3}K^2$.
:::

Bước cuối là chặt. Với một biến Gauss chuẩn tắc $g$, phát biểu (4) đúng với $K^2 = \frac{1}{2}$, và $\lVert g \rVert_{\psi_2} = \sqrt{8/3}$ theo @ex:sgv-norms.

@fig:sgv-tails so sánh ba đuôi trên thang lôgarit. Một đuôi dưới Gauss nằm dưới một parabol quay bề lõm xuống dưới. Đuôi mũ là một đường thẳng, còn đuôi của một biến Student uốn cong lên trên.

::: figure fig:sgv-tails {fig=p8-sgv-tails width=0.8}
Xác suất $\mathbb{P}(|X| \ge t)$ trên thang lôgarit cho ba phân phối. Ở bên phải, từ dưới lên trên: một biến Gauss chuẩn tắc, một biến có $|X|$ theo phân phối mũ với kỳ vọng 1 (đường thẳng $e^{-t}$), và một biến Student với 3 bậc tự do. Đường nét đứt là $2e^{-3t^2/8}$, tức cận (1) của biến Gauss với $K = \sqrt{8/3}$.
:::

::: pitfall pit:sgv-mgf-finite (Hàm sinh mômen hữu hạn là chưa đủ)
Cho $X$ có phân phối Poisson với kỳ vọng 1. Khi đó $\mathbb{E}[e^{\lambda X}] = \exp(e^\lambda - 1)$ hữu hạn với mọi $\lambda$. Nhưng $X$ không phải là dưới Gauss. Xác suất $\mathbb{P}(X = k) = e^{-1}/k!$ ít nhất là $e^{-1 - k\log k}$, và $e^{k^2/s^2 - k\log k}$ tiến tới vô cực với mọi $s$. Phát biểu (4) đòi hỏi một cận dạng $e^{K^2\lambda^2}$, mà ở đây $\log\mathbb{E}[e^{\lambda X}]$ tăng như $e^\lambda$.
:::

::: check chk:sgv-psi2
1. Giả sử $\mathbb{P}(|X| \ge t) \le 2e^{-5t^2}$ với mọi $t \ge 0$. Hãy chặn $\lVert X \rVert_{\psi_2}$ và $\mathbb{E}[X^4]$.
2. Phát biểu (4) sai đối với biến $X = 1$. Chứng minh của “(3) kéo theo (4)” hỏng ở chỗ nào?
:::
