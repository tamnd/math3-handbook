---
title: "Giả thuyết continuum suy rộng"
source: content/F9-forcing/03-choice-gch-in-l/04-gchl-gch.md
source_hash: "79fe52a8"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể trả lời câu hỏi của @sec:gchl-opening. Theo những gì ta biết đến lúc này, một số thực $x$ có thể xuất hiện ở một tầng không đếm được. Ta bắt $x$ trong một mô hình con đếm được, và phép co đưa nó xuống một tầng đếm được.

## Các tập con của một bản số xuất hiện sớm

::: lemma lem:gchl-subsets (Các tập con của $\kappa$ xuất hiện trước $\kappa^+$)
Giả sử $\mathbf{V} = \mathbf{L}$. Cho $\kappa$ là một bản số vô hạn và $A \subseteq \kappa$. Khi đó $A \in L_{\kappa^+}$.
:::

::: proof
Theo $\mathbf{V} = \mathbf{L}$, tập $A$ thuộc một tầng nào đó. Theo phần 1 của @prop:cstr-l-kappa, có một số thứ tự giới hạn $\delta > \kappa$ sao cho $A \in L_\delta$ và $\sigma$ đúng trong $L_\delta$.

*Một mô hình con có lực lượng $\kappa$.* Tập $\kappa \cup \{A\}$ là một tập con của $L_\delta$ và có lực lượng $\kappa$. Tiên đề chọn đúng (@thm:gchl-choice). Vậy ta được dùng định lý Löwenheim-Skolem đi xuống ở dạng tổng quát (@rem:lsk-downward-general). Định lý này cho một tập $X$ với
$$ \kappa \cup \{A\} \subseteq X, \qquad (X, \in) \preccurlyeq (L_\delta, \in), \qquad |X| = \kappa . $$

*Phép co.* Theo @thm:gchl-condensation, phép co là một đẳng cấu $\pi : X \to L_\beta$ với một số thứ tự giới hạn $\beta$ nào đó. Tập $\kappa$ là một tập con bắc cầu của $X$. Vậy $\pi(\gamma) = \gamma$ với mỗi $\gamma < \kappa$. Vì $A \subseteq \kappa \subseteq X$, ta được
$$ \pi(A) = \{\pi(\gamma) : \gamma \in A \cap X\} = \{\gamma : \gamma \in A\} = A . $$
Vậy $A \in L_\beta$.

*Chiều cao.* Ánh xạ $\pi$ là một song ánh, nên $|L_\beta| = |X| = \kappa$. Số thứ tự $\beta$ vô hạn, nên $|\beta| = |L_\beta| = \kappa$ theo @prop:cstr-levels. Vậy $\beta < \kappa^+$, và $A \in L_\beta \subseteq L_{\kappa^+}$.
:::

@fig:gchl-real cho thấy trường hợp $\kappa = \omega$, với một số thực thay cho $A$.

::: figure fig:gchl-real {fig=f9-gchl-real width=0.95}
Một số thực $x$ mà ta tìm thấy trong một tầng lớn $L_\delta$. Một mô hình con đếm được $X$ chứa mọi số tự nhiên và $x$. Phép co biến $X$ thành một tầng đếm được $L_\beta$, và không dời $x$. Vậy $x$ thuộc $L_\beta$, và ngay từ đầu nó đã có mặt trước $\omega_1$.
:::

Chứng minh không nói rằng định nghĩa của $A$ trên một tầng lớn là sai hay vô ích. Chứng minh nói rằng có một định nghĩa thứ hai trên một tầng nhỏ. Phép co biến các tham số $p$ của định nghĩa thứ nhất thành các tập khác $\pi(p)$, và tầng nhỏ nói về $\pi(p)$ những gì tầng lớn nói về $p$.

::: theorem thm:gchl-gch (Gödel: GCH đúng trong L)
Giả sử $\mathbf{V} = \mathbf{L}$. Khi đó $2^\kappa = \kappa^+$ với mỗi bản số vô hạn $\kappa$.
:::

::: proof
Theo @lem:gchl-subsets, $\mathcal{P}(\kappa) \subseteq L_{\kappa^+}$. Lực lượng của $L_{\kappa^+}$ là $\kappa^+$ (@prop:cstr-levels). Vậy $2^\kappa = |\mathcal{P}(\kappa)| \le \kappa^+$. Theo định lý Cantor, $2^\kappa > \kappa$, nên $2^\kappa \ge \kappa^+$.
:::

Cả hai phát biểu đều là định lý của ZF với tiên đề $\mathbf{V} = \mathbf{L}$. Tiên đề chọn không phải là một giả thiết thêm, vì @thm:gchl-choice chứng minh tiên đề này.

## Câu trả lời

Cho $\kappa = \omega$. Với giả thiết $\mathbf{V} = \mathbf{L}$, mỗi số thực thuộc $L_{\omega_1}$, nên mỗi số thực xuất hiện ở một tầng đếm được. Không có số thực mới nào xuất hiện ở $\omega_1$ hay muộn hơn, và $\mathfrak{c} = \aleph_1$. Đây là trường hợp 1 của @sec:gchl-opening.

Mỗi tầng đếm được thiếu một số thực nào đó, và số thực này xuất hiện ở một tầng đếm được sau đó. Vậy các số thứ tự đếm được $\alpha$ mà $L_{\alpha + 1}$ chứa một số thực mới không bị chặn trong $\omega_1$. Các số thực mới không xuất hiện ở mọi bước. Lấy $\alpha$ và $L_\beta$ như trong @ex:gchl-collapse-omega-two. Trong $L_{\omega_2}$, câu nói rằng mỗi số thực thuộc $L_{\omega_1}$ là đúng. Vậy trong $L_\beta$, câu nói rằng mỗi số thực thuộc $L_\alpha$ là đúng, và không có số thực mới nào xuất hiện giữa tầng $\alpha$ và tầng $\beta$. Các số thực đến từng đợt, và không có đợt cuối cùng nào ở phía dưới $\omega_1$.

::: example ex:gchl-powers (Mọi lũy thừa đều đã biết)
Giả sử $\mathbf{V} = \mathbf{L}$. Có $\aleph_1$ số thực, có $\aleph_2$ tập con của $\omega_1$, và có $\aleph_{\omega + 1}$ tập con của $\omega_\omega$. GCH cũng tính được các lũy thừa với cơ số khác (@prop:cof-gch-powers): có $\aleph_1^{\aleph_0} = \aleph_1$ hàm từ $\omega$ vào $\omega_1$, và có $\aleph_\omega^{\aleph_0} = \aleph_{\omega + 1}$ hàm từ $\omega$ vào $\omega_\omega$. Trong số học bản số không còn gì để ngỏ.

Có $2^{\aleph_1} = \aleph_2$ tập các số thực. Chúng xuất hiện ở tầng nào? Cho $S \subseteq \mathcal{P}(\omega)$. Theo @lem:gchl-subsets, $\mathcal{P}(\omega) \subseteq L_{\omega_1}$. Vậy $S$ là một tập con của $L_{\omega_1}$, và $L_{\omega_1}$ là một tập bắc cầu có lực lượng $\aleph_1$. Chứng minh của bổ đề vẫn đúng khi thay $\kappa$ bằng $L_{\omega_1}$. Từ đó $S \in L_{\omega_2}$.
:::

Lập luận trong ví dụ là tổng quát. Nếu $T$ là một tập bắc cầu có lực lượng $\kappa$ và $A \subseteq T$ thì với giả thiết $\mathbf{V} = \mathbf{L}$, cả $T$ lẫn $A$ đều thuộc $L_{\kappa^+}$. Vậy $L_{\kappa^+}$ chứa đúng những tập mà bao đóng bắc cầu có không quá $\kappa$ phần tử, và $H(\kappa^+) = L_{\kappa^+}$.

*Nếu $\mathbf{V} \ne \mathbf{L}$ thì sao?* Khi đó định lý nói về mô hình trong. Trong $\mathbf{L}$, các câu AC và GCH đúng, và $\mathbf{L}$ có các bản số của riêng mình. Mọi số thực của $\mathbf{L}$ thuộc $L_\gamma$ với $\gamma = \omega_1^{\mathbf{L}}$, và số thứ tự này có thể đếm được (@ex:cstr-cardinals). Trong $\mathbf{V}$ có thể có nhiều số thực hơn, và định lý không nói gì về số lượng của chúng.

::: pitfall
Chứng minh không dùng được cho một tập con $B$ của $\omega_1$ và một mô hình con đếm được. Trong trường hợp này $\pi(B) = B \cap \alpha$ theo @eq:gchl-restrict, và đây là một tập khác nếu $B$ không bị chặn trong $\omega_1$. Để giữ một tập con của $\kappa$ ở nguyên chỗ cũ, ta cần $\kappa \subseteq X$, nên $X$ có ít nhất là $\kappa$ phần tử. Đó là lý do vì sao cận là $\kappa^+$ mà không nhỏ hơn.
:::

::: check chk:gchl-gch
1. Chứng minh của @lem:gchl-subsets dùng ở đâu việc $\kappa$ là một bản số, chứ không phải một số thứ tự như $\omega + \omega$?
2. Trong chứng minh, ta lấy $A \in X$. Điều gì hỏng nếu $\kappa \subseteq X$ nhưng $A \notin X$?
3. Giả sử $\mathbf{V} = \mathbf{L}$. Ta tìm thấy mọi hàm từ $\omega$ vào $\omega$ trong tầng nào?
4. Vì sao $\delta$ trong chứng minh nói chung không phải là một bản số?
:::
