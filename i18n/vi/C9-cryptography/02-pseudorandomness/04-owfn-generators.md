---
title: "Bộ sinh từ hoán vị"
source: content/C9-cryptography/02-pseudorandomness/04-owfn-generators.md
source_hash: "c9a4d1b7"
translator: agent
reviewed_by: ""
---

Một hoán vị một chiều $f$ cùng với một bit lõi cứng $b$ cho ra nhiều hơn một bit so với những gì ta đưa vào. Gửi hạt giống $s$ tới xâu $f(s)$ theo sau là bit $b(s)$. $\lambda$ bit đầu tiên phân phối đều một cách hoàn hảo, vì $f$ là một song ánh. Bit cuối được xác định bởi các bit còn lại, nhưng một kẻ tấn công hiệu quả không tính được nó. Vậy cả xâu nên trông như ngẫu nhiên.

::: theorem thm:owfn-prg-permutation (Thêm một bit)
Cho $f$ là một hoán vị một chiều của $\{0, 1\}^\lambda$ với mỗi $\lambda$, và cho $b$ là một bit lõi cứng của $f$. Khi đó
$$ G(s) = f(s) \,\|\, b(s) $$
là một bộ sinh giả ngẫu nhiên an toàn với độ giãn $\lambda + 1$.

Ở dạng chính xác: với mỗi bộ phân biệt $\mathcal{D}$ chống lại $G$ có một kẻ tấn công $\mathcal{B}$ trong trò chơi của @def:owfn-hard-core với $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{D})$. Nó chạy $\mathcal{D}$ một lần và tung thêm một đồng xu.
:::

::: proof
$\mathcal{B}$ nhận $y = f(s)$. Nó rút $u \leftarrow \{0, 1\}$ và chạy $\mathcal{D}$ trên $y \,\|\, u$. Nếu $\mathcal{D}$ trả về 1, nó trả về $u$, và trong trường hợp ngược lại nó trả về $u \oplus 1$. Ý tưởng là $\mathcal{D}$ nói 1 thường xuyên hơn khi bit đúng.

Đặt $p = \Pr[\mathcal{D}(f(s) \,\|\, b(s)) = 1]$ và $\bar p = \Pr[\mathcal{D}(f(s) \,\|\, (b(s) \oplus 1)) = 1]$. Bit $u$ đúng với xác suất $\frac12$, độc lập với $s$. Nếu nó đúng, $\mathcal{B}$ thắng khi $\mathcal{D}$ trả về 1. Nếu nó sai, $\mathcal{B}$ thắng khi $\mathcal{D}$ trả về 0. Vậy
$$ \Pr[\mathcal{B} \text{ thắng}] = \tfrac12 p + \tfrac12 (1 - \bar p) = \tfrac12 + \tfrac12(p - \bar p) . $$
Xâu $f(s) \,\|\, u$ phân phối đều trên $\{0, 1\}^{\lambda+1}$, vì $f$ là một song ánh. Vậy $\mathcal{D}$ trả về 1 trên một xâu phân phối đều với xác suất $\frac12(p + \bar p)$, và
$$ \Pr[\mathcal{D}(G(s)) = 1] - \Pr[\mathcal{D}(u') = 1] = p - \tfrac12(p + \bar p) = \tfrac12(p - \bar p) $$ {#eq:owfn-one-bit}
với $u'$ phân phối đều. Hai hiệu này bằng nhau. Nếu $\mathcal{D}$ hiệu quả thì $\mathcal{B}$ cũng vậy, và lợi thế của nó không đáng kể.
:::

Theo @thm:owfn-goldreich-levin, mỗi hoán vị một chiều cho một cặp như vậy: dùng $g(x, r) = (f(x), r)$ và bit $\langle x, r \rangle$.

Một bit độ giãn là đủ. Giữ $\lambda$ bit đầu tiên của $G(s)$ làm một trạng thái bí mật mới, đưa ra bit cuối, và lặp lại, như trong @fig:owfn-stretch.

::: figure fig:owfn-stretch {fig=c9-owfn-stretch width=0.92}
Bốn bước của chuỗi. Hộp $G$ gửi một trạng thái gồm $\lambda$ bit tới trạng thái tiếp theo và một bit đầu ra. Các trạng thái giữa các hộp được giữ bí mật.
:::

::: proposition prop:owfn-stretch (Từ một bit tới nhiều bit)
Cho $G$ là một bộ sinh giả ngẫu nhiên an toàn với độ giãn $\lambda + 1$, và cho $\ell$ là một đa thức với $\ell(\lambda) \ge 1$. Với $s \in \{0, 1\}^\lambda$, đặt $s_0 = s$ và viết $G(s_{i-1}) = s_i \,\|\, z_i$ với $s_i \in \{0, 1\}^\lambda$ và $z_i \in \{0, 1\}$, với $i = 1, \ldots, \ell(\lambda)$. Khi đó
$$ G^\ell(s) = z_1 z_2 \cdots z_\ell \,\|\, s_\ell $$ {#eq:owfn-stretch}
là một bộ sinh giả ngẫu nhiên an toàn với độ giãn $\ell(\lambda) + \lambda$.

Ở dạng chính xác: với mỗi bộ phân biệt $\mathcal{D}$ chống lại $G^\ell$ có một bộ phân biệt $\mathcal{B}$ chống lại $G$ với $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{D})/\ell$. Nó chạy $\mathcal{D}$ một lần và chạy $G$ nhiều nhất là $\ell - 1$ lần.
:::

@exr:owfn-stretch yêu cầu chứng minh. Biến lai $H_i$ bắt đầu bằng $i$ bit cân đối và một trạng thái phân phối đều $s_i$, rồi chạy chuỗi từ trạng thái này. Vậy $H_0$ là đầu ra của $G^\ell$ và $H_\ell$ phân phối đều, và một bước từ $H_{i-1}$ tới $H_i$ thay một đầu ra của $G$ bằng một xâu phân phối đều. Ta cũng có thể bỏ trạng thái cuối $s_\ell$ khi $\ell > \lambda$. Theo quy tắc 2 của @prop:secd-indist-equivalence, xâu $z_1 \cdots z_\ell$ vẫn không phân biệt được với phân phối đều.

::: example ex:owfn-stretch-numbers (Cái giá của một đầu ra dài)
Với 128 KiB đầu ra, tức là $2^{20}$ bit, độ hao hụt là $2^{20}$. Giả sử mỗi bộ phân biệt với một thời gian cho trước có lợi thế không quá $2^{-80}$ chống lại $G$. Khi đó một bộ phân biệt chống lại $G^\ell$ có thời gian nhỏ hơn một lượng bằng chi phí của $2^{20}$ lần chạy $G$ có lợi thế không quá $2^{-60}$. Cận này giảm tuyến tính theo độ dài chứ không theo hàm mũ. Với mỗi đa thức $\ell$, lợi thế vẫn không đáng kể.
:::

::: pitfall pit:owfn-state (Một trạng thái bị lộ là chấm dứt sự an toàn)
Trạng thái $s_i$ xác định mọi bit về sau. Nếu một kẻ tấn công đọc được bộ nhớ của máy tại bước $i$, mọi đầu ra về sau đều mất. Nếu $f$ là một hoán vị với $G(s) = f(s) \,\|\, b(s)$ và một chương trình in ra một trạng thái $s_i$ cùng với các bit về sau, kẻ tấn công tính được các bit này. Trạng thái cuối trong @eq:owfn-stretch được phép lộ ra chỉ vì không có gì được tính từ nó.
:::

::: check chk:owfn-generators
1. Chứng minh của @thm:owfn-prg-permutation dùng việc $f$ là một song ánh ở đâu?
2. $G$ có độ giãn $\lambda + 1$, và bạn cần $3\lambda$ bit từ một hạt giống gồm $\lambda$ bit, kể cả trạng thái cuối. Chuỗi có bao nhiêu bước, và độ hao hụt là bao nhiêu?
3. Cho $G$ là một bộ sinh giả ngẫu nhiên an toàn. Hàm $s \mapsto G(s) \oplus 1^{\ell(\lambda)}$, hàm lật mọi bit, có phải cũng là một bộ sinh như vậy không?
:::
