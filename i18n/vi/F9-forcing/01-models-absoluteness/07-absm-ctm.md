---
title: "Các mô hình bắc cầu đếm được"
source: content/F9-forcing/01-models-absoluteness/07-absm-ctm.md
source_hash: "e6dcac5b"
translator: agent
reviewed_by: ""
---

Phương pháp forcing bắt đầu từ một tập $M$ đếm được, bắc cầu và là một mô hình của các tiên đề mà ta cần. Mục này dựng các tập như vậy. Từ đây trở đi ta lại làm việc trong ZFC.

## Tiên đề nào là khó?

Dễ làm cho các tiên đề cặp và vô hạn đúng trong một tập bắc cầu đếm được. Bắt đầu với $M_0 = \omega \cup \{\omega\}$, và đặt $M_{n+1}$ là $M_n$ được thêm mọi cặp $\{a, b\}$ gồm các phần tử của $M_n$. Khi đó $M = \bigcup_n M_n$ là một tập như vậy.

Phương pháp này có vẻ thất bại với tiên đề tập lũy thừa. Nếu ta thêm $\mathcal{P}(\omega)$ và vẫn muốn có tính bắc cầu thì $M$ nhận mọi tập con của $\omega$ và không đếm được. Nhưng phép thử của Mục 1.3 không đòi hỏi $\mathcal{P}(\omega)$. Nó đòi hỏi một tập $p \in M$ chứa các tập con của $\omega$ *thuộc $M$*. Ta có thể bỏ ra ngoài hầu hết các tập con.

## Định lý

::: definition def:absm-ctm (Mô hình bắc cầu đếm được)
Cho $\Lambda$ là một tập các câu của lý thuyết tập hợp. Một **mô hình bắc cầu đếm được** của $\Lambda$ là một tập bắc cầu đếm được $M$ sao cho mỗi câu của $\Lambda$ đúng trong $M$.
:::

::: theorem thm:absm-ctm (Mô hình bắc cầu đếm được của các danh sách hữu hạn)
Cho $\varphi_1, \dots, \varphi_n$ là các câu mà ZFC chứng minh được. Khi đó ZFC chứng minh được rằng có một tập bắc cầu đếm được $M$ trong đó $\varphi_1, \dots, \varphi_n$ đúng.
:::

Đây lại là một sơ đồ, với một định lý của ZFC cho mỗi danh sách hữu hạn. @fig:absm-ctm cho thấy ba bước của chứng minh.

::: figure fig:absm-ctm {fig=f9-absm-ctm width=0.95}
Ba bước. Bên trái: một tầng $V_\beta$ trong đó danh sách đúng. Ở giữa: một mô hình con sơ cấp đếm được $N$ của $V_\beta$. Tập này có các chỗ hổng, nên nó không bắc cầu. Bên phải: phép co lấp các chỗ hổng và cho tập bắc cầu đếm được $M$. Các đường đứt nét cho thấy ba điểm của $N$ đi đến đâu.
:::

::: proof
Ta thêm tiên đề ngoại diên vào danh sách nếu nó chưa có ở đó.

*Phản chiếu.* Theo @thm:cum-reflection, có một số thứ tự $\beta$ sao cho $V_\beta$ phản chiếu mỗi $\varphi_i$. Các câu $\varphi_i$ đúng, vì ZFC chứng minh được chúng. Vậy chúng đúng trong $V_\beta$.

*Một mô hình con đếm được.* Theo định lý Löwenheim-Skolem đi xuống (@thm:lsk-downward), có một tập đếm được $N$ với $(N, \in) \preccurlyeq (V_\beta, \in)$. Vậy các câu $\varphi_i$ đúng trong $N$.

*Phép co.* Quan hệ $\in$ bị chặn dưới tốt trên $N$ theo tiên đề chính quy. Nó có tính ngoại diên trên $N$, vì tiên đề ngoại diên đúng trong $N$. Theo định lý Mostowski (@thm:tfr-mostowski), có một tập bắc cầu $M$ và một đẳng cấu $\pi$ từ $(N, \in)$ đến $(M, \in)$. Một đẳng cấu bảo toàn tính đúng của mọi câu (@thm:fol-isomorphism-invariance). Vậy các $\varphi_i$ đúng trong $M$. Tập $M$ đếm được, vì $N$ đếm được.
:::

Trong hai bước cuối, tính đúng là quan hệ thỏa mãn trong một tập, còn trong bước đầu nó là sự tương đối hóa. @lem:absm-two-readings nối hai cách hiểu này.

::: lemma lem:absm-collapse (Phép co cố định những gì)
Cho $N$ là một tập sao cho tiên đề ngoại diên đúng trong $(N, \in)$, và cho $\pi: N \to M$ là phép co của nó.

1. Ta có $\pi(x) = \{\pi(y) : y \in x \cap N\}$ với mỗi $x \in N$.
2. Nếu $T \subseteq N$ là bắc cầu thì $\pi(x) = x$ với mỗi $x \in T$.
:::

::: proof
Phần 1 là phép đệ quy của @thm:tfr-mostowski cho quan hệ $\in$. Với phần 2, ta dùng quy nạp theo $\in$. Cho $x \in T$, và giả sử $\pi(y) = y$ với mọi $y \in x$. Vì $T$ là bắc cầu, ta có $x \subseteq T \subseteq N$, nên $x \cap N = x$. Theo phần 1, $\pi(x) = \{\pi(y) : y \in x\} = x$.
:::

Chẳng hạn, cho $N = \{0, 2, \{2\}\}$. Ở đây thiếu $1$, nên $\pi(0) = 0$, $\pi(2) = \{\pi(0)\} = 1$ và $\pi(\{2\}) = \{1\}$.

::: corollary cor:absm-ctm-parameters (Mô hình chứa các phần tử cho trước)
Cho $\varphi_1, \dots, \varphi_n$ là các câu mà ZFC chứng minh được, và cho $\psi_1(\bar{x}), \dots, \psi_k(\bar{x})$ là các công thức. ZFC chứng minh được điều sau. Với mỗi tập bắc cầu đếm được $T$, có một tập bắc cầu đếm được $M$ với $T \subseteq M$ và $T \in M$, trong đó các $\varphi_i$ đúng, và sao cho $\psi_j^M(\bar{a}) \iff \psi_j(\bar{a})$ với mọi $\bar{a} \in T$ và mọi $j$.
:::

::: proof
Trong chứng minh trên, chọn $\beta$ lớn hơn hạng của $T$ sao cho $V_\beta$ phản chiếu cả các $\psi_j$. Tập $T' = T \cup \{T\}$ là đếm được và bắc cầu, và $T' \subseteq V_\beta$. Chọn $N$ với $T' \subseteq N$, điều mà @thm:lsk-downward cho phép. Theo @lem:absm-collapse, $\pi$ là ánh xạ đồng nhất trên $T'$. Vậy $T' \subseteq M$. Với $\bar{a} \in T$, ta có
$$ \psi_j(\bar{a}) \iff \psi_j^{V_\beta}(\bar{a}) \iff \psi_j^N(\bar{a}) \iff \psi_j^M(\pi(\bar{a})) , $$
và $\pi(\bar{a}) = \bar{a}$.
:::

Vậy một mô hình bắc cầu đếm được có thể chứa một số thực bất kỳ cho trước, hoặc một số thứ tự đếm được bất kỳ cho trước. Nó không thể chứa tất cả chúng cùng một lúc.

## Bên trong và bên ngoài

::: example ex:absm-two-views (Đường thẳng thực trong một mô hình đếm được)
Cho $M$ là một mô hình bắc cầu đếm được của một danh sách các tiên đề. Danh sách này chứa các tiên đề ngoại diên, cặp, hợp, tập lũy thừa, vô hạn, và hữu hạn tiên đề tách mà ta dùng dưới đây. Ta so sánh điều $M$ nói về $\mathcal{P}(\omega)$ với điều ta biết trong $\mathbf{V}$.

*Tập lũy thừa.* Theo phần 5 của @prop:absm-axiom-tests, tập $P = \mathcal{P}(\omega) \cap M$ thuộc $M$, và $M$ nói rằng $P$ là tập lũy thừa của $\omega$. Trong $\mathbf{V}$, tập $P$ đếm được, vì $M$ đếm được. Nó vô hạn, vì nó chứa mỗi $\{n\}$. Vậy có một song ánh $g : \omega \to P$ trong $\mathbf{V}$.

*Một số thực nằm ngoài $M$.* Đặt
$$ d = \{n \in \omega : n \notin g(n)\} . $$
Khi đó $d \ne g(n)$ với mỗi $n$, vì $n$ thuộc đúng một trong hai tập này. Vậy $d$ không thuộc $P$. Nhưng $d \subseteq \omega$, nên $d \notin M$.

*Song ánh nằm ngoài $M$.* Nếu $g$ thuộc $M$ thì $d$ thuộc $M$ theo tiên đề tách trong $M$, vì “$n \notin g(n)$” là một công thức $\Delta_0$ với tham số $g$. Vậy $g \notin M$. Cùng lập luận đó, với một hàm $h \in M$ bất kỳ từ $\omega$ vào $P$, cho một tập $d_h \in P$ không phải là giá trị của $h$. Vậy $M$ đúng khi nó nói rằng $P$ không đếm được. Điều đó có nghĩa là không hàm nào trong $M$ ánh xạ $\omega$ lên toàn bộ $P$.
:::

@fig:absm-two-views cho thấy hai cách nhìn.

::: figure fig:absm-two-views {fig=f9-absm-two-views width=0.95}
Cùng một tập $P = \mathcal{P}(\omega) \cap M$, nhìn từ bên trong và từ bên ngoài. Bên trái: người sống trong $M$ thấy rằng mỗi danh sách $h$ trong $M$ bỏ sót một phần tử của $P$. Bên phải: trong $\mathbf{V}$, song ánh $g$, với các mũi tên đứt nét, đạt đến toàn bộ $P$. Song ánh $g$ và tập đường chéo $d$ nằm ngoài khung của $M$.
:::

Hiện tượng này được gọi là nghịch lý Skolem. Không có mâu thuẫn nào: “không đếm được” là một khái niệm $\Pi_1$, và nó chỉ chắc chắn đi xuống. Trong Chương 4, ta chọn một tập mới $d$ cẩn thận hơn, vì một tập tùy ý có thể phá hỏng các tiên đề. Chẳng hạn, tập đó có thể mã hóa một song ánh từ $\omega$ lên tập các số thứ tự của $M$.

## Các số thứ tự của một mô hình

::: proposition prop:absm-height (Chiều cao của một mô hình)
Cho $M$ là một tập bắc cầu đếm được trong đó các tiên đề của ZF đúng. Chỉ cần một danh sách hữu hạn các tiên đề này đúng, nếu danh sách đủ dài cho chứng minh. Đặt $\alpha = M \cap \mathbf{Ord}$.

1. Số $\alpha$ là một số thứ tự giới hạn đếm được lớn hơn $\omega$. Nó là số thứ tự nhỏ nhất không thuộc $M$.
2. Ta có $M \subseteq V_\alpha$, và $V_\beta^M = V_\beta \cap M$ với mỗi $\beta < \alpha$.
3. Số thứ tự nhỏ nhất trong $M$ mà $M$ gọi là không đếm được là một số thứ tự đếm được $\omega_1^M$ với $\omega < \omega_1^M < \alpha$.
:::

::: proof
*Phần 1.* Công thức “$x$ là một số thứ tự” là tuyệt đối, nên $\alpha$ là tập mọi số thứ tự thuộc $M$. Tập này bắc cầu như $M$, và một tập bắc cầu các số thứ tự là một số thứ tự. Nó đếm được, vì $M$ đếm được. Nếu $\beta \in M$ thì $\beta \cup \{\beta\} \in M$ theo các tiên đề cặp và hợp trong $M$. Vậy $\alpha$ là số thứ tự giới hạn. Ta có $\omega \in M$ theo phần 7 của @prop:absm-axiom-tests. Vì $\alpha \notin \alpha$, số thứ tự $\alpha$ không thuộc $M$, còn mọi số thứ tự nhỏ hơn thì thuộc tập này.

*Phần 2.* Hạng là tuyệt đối theo @prop:absm-recursive-notions. Vậy $\operatorname{rank}(x) \in M$ với $x \in M$, và điều này cho $\operatorname{rank}(x) < \alpha$ và $x \in V_\alpha$. Tầng $V_\beta$ là tập mọi $x$ với $\operatorname{rank}(x) < \beta$. Trong $M$, điều này cho $\{x \in M : \operatorname{rank}(x) < \beta\} = V_\beta \cap M$.

*Phần 3.* Định lý Hartogs (@thm:crd-hartogs) đúng trong $M$, nếu danh sách có các tiên đề mà chứng minh của nó dùng. Vậy $M$ có một số thứ tự mà nó gọi là không đếm được. Mọi số thứ tự trong $M$ đều nhỏ hơn $\alpha$, nên chúng đếm được. Ta có $\omega_1^M > \omega$, vì $M$ chứa ánh xạ đồng nhất trên $\omega$.
:::

@fig:absm-ctm cho thấy $\alpha$ là chiều cao của $M$. Các bản số thật duy nhất trong $M$ là $0, 1, 2, \dots$ và $\omega$. Mọi bản số khác của $M$, như $\omega_1^M$ và $\omega_2^M$, là các số thứ tự đếm được mà $M$ coi là bản số.

## Vì sao không phải mọi tiên đề cùng một lúc?

Việc có một mô hình cho mọi tiên đề của ZFC là một câu duy nhất, theo Mục 1.2. Nếu ZFC phi mâu thuẫn thì nó không chứng minh được câu này.

::: proposition prop:absm-no-model (Không có chứng minh về một mô hình của ZFC)
Nếu ZFC phi mâu thuẫn thì ZFC không chứng minh được rằng có một tập $M$ với một quan hệ $E$ sao cho $(M, E)$ là một mô hình của ZFC.
:::

::: proof
Nếu một lý thuyết có một mô hình thì nó phi mâu thuẫn, và ZFC chứng minh được sự kiện này. Vậy một chứng minh về sự tồn tại của một mô hình của ZFC cho một chứng minh của $\mathrm{Con}(\text{ZFC})$ trong ZFC. Theo định lý bất toàn thứ hai của Gödel (@thm:inc-second), khi đó ZFC mâu thuẫn. Định lý ấy được phát biểu cho các lý thuyết trong ngôn ngữ của số học. Nó áp dụng được cho ZFC qua các câu số học mà ZFC chứng minh được về $\omega$, như trong @cor:cum-not-finite.
:::

Một mô hình bắc cầu đòi hỏi nhiều hơn tính phi mâu thuẫn. Nếu ZFC phi mâu thuẫn thì nó có một mô hình $(M, E)$ theo @thm:henk-model-existence, nhưng $E$ không nhất thiết bị chặn dưới tốt. Nếu có một bản số không đạt tới được thì có một mô hình bắc cầu đếm được của toàn bộ ZFC (@exr:absm-inaccessible-ctm).

## Câu “cho $M$ là một mô hình bắc cầu đếm được của ZFC” nghĩa là gì

Các sách về phương pháp forcing bắt đầu các chứng minh bằng câu “Cho $M$ là một mô hình bắc cầu đếm được của ZFC”. Từ Chương 4 trở đi, ta cũng làm như vậy. Đó là một cách nói ngắn, và nó thay cho đoạn sau:

> Ta cố định một danh sách hữu hạn $\Lambda$ các tiên đề của ZFC. Danh sách này chứa các tiên đề mà lập luận dùng trong $M$, và nó đủ dài. Cho $M$ là một mô hình bắc cầu đếm được của $\Lambda$. Một tập $M$ như vậy tồn tại theo @thm:absm-ctm.

Mỗi lập luận là một văn bản hữu hạn, nên nó dùng hữu hạn tiên đề trong $M$. Ta không in danh sách này ra.

Chừng đó là đủ để chứng minh rằng $\neg$CH phi mâu thuẫn với ZFC. Sau đây là kế hoạch, mà Mục 5.8 thực hiện. Giả sử ZFC cùng với $\neg$CH là mâu thuẫn. Chứng minh của một mâu thuẫn chỉ dùng hữu hạn tiên đề $\sigma_1, \dots, \sigma_k$ của ZFC, và $\neg$CH. Với các $\sigma_i$ này, lý thuyết forcing cho một danh sách hữu hạn $\Lambda$ và một chứng minh trong ZFC. Chứng minh đó cho thấy rằng mỗi mô hình bắc cầu đếm được $M$ của $\Lambda$ có một mở rộng $M[G]$ trong đó $\sigma_1, \dots, \sigma_k$ và $\neg$CH đúng. Theo @thm:absm-ctm, ZFC chứng minh được rằng có một $M$ như vậy. Vậy ZFC chứng minh được rằng có một tập trong đó $\sigma_1, \dots, \sigma_k, \neg$CH đều đúng. Nhưng không tập nào là mô hình của các câu dẫn đến một mâu thuẫn. Vậy ZFC mâu thuẫn.

Không bước nào giả thiết rằng có một mô hình bắc cầu của toàn bộ ZFC.

::: check chk:absm-ctm
1. Trong ba bước của chứng minh của @thm:absm-ctm, bước nào cần tiên đề ngoại diên có trong danh sách?
2. Cho $N = \{0, \{0\}, \omega\}$. Tìm giá trị $\pi(\omega)$ của phép co. Tập $N$ có phải là một mô hình con sơ cấp của một $V_\beta$ nào đó không?
3. Cho $M$ là một mô hình bắc cầu đếm được của một danh sách dài. Tập $M$ có chứa mỗi tập hữu hạn các số tự nhiên không? Nó có chứa mỗi tập các số tự nhiên mà một chương trình có thể liệt kê không?
4. Một sinh viên nói: “ZFC chứng minh được mỗi tiên đề của nó, và với mỗi danh sách hữu hạn các tiên đề, ZFC chứng minh được rằng có một mô hình. Theo tính compact, ZFC chứng minh được rằng ZFC có một mô hình.” Lỗi nằm ở đâu?
:::
