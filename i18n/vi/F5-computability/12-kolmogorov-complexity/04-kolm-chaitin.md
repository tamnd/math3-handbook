---
title: "Định lý bất toàn của Chaitin"
source: content/F5-computability/12-kolmogorov-complexity/04-kolm-chaitin.md
source_hash: "c710ccc2"
translator: agent
reviewed_by: ""
---

Phép tìm kiếm của @thm:kolm-uncomputable có thể duyệt qua các chứng minh thay cho các giá trị của $g$. Khi đó nó cho thấy một lý thuyết chỉ chứng minh được $C(x) > L$ với các $L$ nhỏ.

## Độ phức tạp trong số học

Tập $\{ (n, L) : C(\mathrm{str}(n)) \le L \}$ là c.e. theo @prop:kolm-from-above. Theo @thm:ginc-ce-sigma-one, một công thức $\Sigma_1$ $\eta(u, v)$ của $\mathcal{L}_A$ định nghĩa nó trong $\mathfrak{N}$. Ta cố định $\eta$, và đọc câu $\neg \eta(\bar{n}, \bar{L})$ là “$C(x) > L$” với $x = \mathrm{str}(n)$. Câu này đúng khi và chỉ khi $C(x) > L$.

::: theorem thm:kolm-chaitin (Định lý bất toàn của Chaitin) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Cho $T \supseteq \mathsf{Q}$ là một lý thuyết nhất quán trong $\mathcal{L}_A$ có tập tiên đề c.e. Tồn tại một số $L_T$ sao cho $T$ không chứng minh câu $\neg \eta(\bar{n}, \bar{L})$ nào với $L \ge L_T$. Thế nhưng $C(x) > L_T$ với mọi xâu $x$ trừ hữu hạn xâu.
:::

::: proof
Trước hết, mỗi định lý $\neg \eta(\bar{n}, \bar{L})$ của $T$ đều đúng. Nếu nó sai thì $\eta(\bar{n}, \bar{L})$ là một câu $\Sigma_1$ đúng, nên $\mathsf{Q}$ chứng minh nó (@thm:ginc-sigma-one-complete), và $T$ cũng vậy. Khi đó $T$ sẽ không nhất quán.

Các định lý của $T$ tạo thành một tập c.e. (@thm:cenum-theories). Gọi $M_T$ là máy mà trên $p$ đặt $L = \mathrm{num}(p)$, liệt kê các định lý của $T$, và dừng ở định lý đầu tiên $\neg \eta(\bar{n}, \bar{m})$ có $m \ge L$. Nó in ra $\mathrm{str}(n)$. Gọi $c_T = c_{M_T}$ là hằng số của @thm:kolm-invariance, và gọi $L_T$ là $L$ nhỏ nhất có $L \ge \log_2(L + 1) + c_T$.

Giả sử $T$ chứng minh một câu $\neg \eta(\bar{n}, \bar{m})$ nào đó với $m \ge L_T$. Khi đó $M_T$ dừng trên $\mathrm{str}(L_T)$ và in ra một xâu $x$ mà $T$ chứng minh $C(x) > m'$ với $m' \ge L_T$. Theo đoạn đầu, $C(x) > m' \ge L_T$. Nhưng
$$ C(x) \le C_{M_T}(x) + c_T \le |\mathrm{str}(L_T)| + c_T \le \log_2(L_T + 1) + c_T \le L_T , $$
mâu thuẫn. Cuối cùng, có nhiều nhất $2^{L_T + 1} - 1$ xâu có $C(x) \le L_T$, vì mỗi xâu như vậy có một mô tả độ dài nhiều nhất là $L_T$.
:::

@fig:kolm-chaitin minh họa định lý. Với mỗi độ dài $n$, các giá trị $C(x)$ không vượt quá đường $n + c$, và hơn một nửa trong số đó nằm ở $n - 1$ hoặc cao hơn (@thm:kolm-incompressible với $c = 1$). Các định lý của $T$ về $C$ đều nằm dưới đường $L_T$, trong khi các giá trị của $C$ tiếp tục đi lên.

::: figure fig:kolm-chaitin {fig=f5-kolm-chaitin width=0.9}
Các giá trị $C(x)$ theo $n = |x|$. Chúng không vượt quá đường $n + c$, và hơn một nửa số xâu của mỗi độ dài không thấp hơn đường $n - 1$. Một lý thuyết c.e. nhất quán $T \supseteq \mathsf{Q}$ chỉ chứng minh “$C(x) > L$” phía dưới đường $L_T$. Phía trên đường đó, mọi mệnh đề đúng “$C(x) > L_T$” đều không chứng minh được trong $T$.
:::

## Hai kiểu bất toàn

Định lý của Kleene (@thm:ginc-undecidable) cho thấy mỗi lý thuyết $T$ như vậy để lại một câu không quyết định được. Định lý của Chaitin cho cả một họ [@chaitin1974]: các câu $\Pi_1$ đúng “$C(x) > L_T$”, mỗi câu cho một $x$, trừ hữu hạn ngoại lệ, đều không chứng minh được. Vậy $T$ không chứng minh được, với bất kỳ xâu nào có độ dài từ $L_T + 1$ trở lên, rằng xâu đó không nén được.

Chứng minh của Kleene ở Chương 9 xuất phát từ các tập không tách được bằng tập quyết định được của Chương 8 (@thm:cenum-inseparable), còn chứng minh của Chaitin xuất phát từ nghịch lý Berry. Không nên đọc $L_T$ như lượng thông tin chính xác trong các tiên đề của $T$. Nó phụ thuộc vào $U$, vào $\eta$ và vào chương trình liệt kê các định lý.

::: check chk:kolm-chaitin
1. Chứng minh dùng giả thiết $T$ chứa $\mathsf{Q}$ ở đâu?
2. $T$ có chứng minh được $C(x) > 3$ với một $x$ nào đó không, nếu $L_T > 3$?
3. $M_T$ tìm một xâu mà $T$ chứng minh có độ phức tạp trên $L_T$. Vì sao điều này không làm $T$ mâu thuẫn?
:::
