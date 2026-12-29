---
title: "Tính độc lập với các tiên đề của ETCS"
source: content/F10-topos-theory/09-cohen-topos/09-cotp-independence.md
source_hash: "ff0edcdf"
translator: agent
reviewed_by: ""
---

Bây giờ ta có hai topos có tiên đề chọn: một topos trong đó $\mathsf{ICH}$ đúng và một topos trong đó nó không đúng. Các thương của topos theo bộ lọc biến chúng thành các mô hình của ETCS. Còn một chỗ hở. Tính đúng đắn của logic bậc nhất cần các mô hình là các tập hợp, còn một topos các bó có một lớp thực sự các vật. Trước hết ta thu nhỏ mỗi topos về một phần logic nhỏ.

## Đọc một câu trong một topos có đủ phần tử toàn cục

Các tiên đề của một topos và bốn điều kiện của @def:etop-etcs là các câu bậc nhất trong ngôn ngữ của các phạm trù. Ngôn ngữ này có một loại duy nhất, loại của các mũi tên, với nguồn, đích và phép hợp thành. Ta gọi tập các câu này là ETCS. Một phạm trù nhỏ thỏa mãn chúng là một cấu trúc cho ngôn ngữ này, một mô hình của ETCS.

Gọi $\mathcal{M}$ là một mô hình. Viết các mục Kripke-Joyal của @thm:intl-kripke-joyal tại giai đoạn $1$ và cho các phần tử toàn cục $a$. Vì $\mathcal{M}$ có đủ phần tử toàn cục, các mục này trở thành các mục của Tarski, với các biến chạy trên các phần tử toàn cục.

1. Với $\vee$: nếu $[p_1, p_2] \colon V_1 + V_2 \to 1$ là một toàn cấu, thì các ảnh của $V_1$ và $V_2$ trong $\operatorname{Sub}(1) = \{0, 1\}$ có hợp bằng $1$. Vậy một trong hai ảnh là $1$, chẳng hạn ảnh của $V_1$. Khi đó $V_1$ không phải là vật đầu, và nó có một phần tử toàn cục $v$ theo @prop:etop-well-pointed. Hạn chế dọc theo $v$ cho $1 \Vdash \phi(a)$.
2. Với $\exists$: một toàn cấu $V \to 1$ có $V$ không phải là vật đầu, và một phần tử toàn cục $v$ của $V$ biến $V \Vdash \phi(a e, b)$ thành $1 \Vdash \phi(a, b v)$.
3. Với $\forall$: giả sử rằng $1 \Vdash \phi(a, b)$ với mỗi phần tử toàn cục $b$ của $B$. Vật con của $B$ được định nghĩa bởi $\phi(a, y)$ chứa mỗi phần tử toàn cục, nên phần bù của nó không có phần tử toàn cục nào. Phần bù là vật đầu theo @prop:etop-well-pointed, nên vật con là $B$, và $1 \Vdash \forall y \, \phi(a)$ theo phần 8 của @thm:intl-kripke-joyal.
4. Với $\Rightarrow$: một vật đầu $V$ cưỡng bức mọi công thức. Vậy giả sử $V \Vdash \phi(a \, !_V)$ với $V$ không phải là vật đầu. Một phần tử toàn cục của $V$ chỉ ra rằng $a^{-1} [\![ \phi ]\!] \in \operatorname{Sub}(1)$ khác $0$, nên nó là $1$ và $1 \Vdash \phi(a)$. Nếu từ đó suy ra $1 \Vdash \psi(a)$, thì phép hạn chế cho $V \Vdash \psi(a \, !_V)$.

Chiều ngược lại của mỗi mục là rõ, và $1 \not\Vdash \bot$ vì $1 \not\cong 0$. Vậy một câu $\phi$ của ngôn ngữ nội tại là hằng đúng trong $\mathcal{M}$ khi và chỉ khi cách đọc Tarski của nó trên các phần tử toàn cục là đúng. Cách đọc này là một câu bậc nhất về $\mathcal{M}$.

Gọi $\sigma_{\mathsf{ICH}}$ là câu nói rằng: với mỗi vật số tự nhiên $N$ và mỗi cách chọn các vật tập lũy thừa và các tích, cách đọc Tarski của $\mathsf{ICH}$ là đúng. Mọi vật này là duy nhất sai khác đẳng cấu, và cách đọc không thay đổi qua đẳng cấu. Vậy $\mathcal{M} \models \sigma_{\mathsf{ICH}}$ khi và chỉ khi $\mathsf{ICH}$ hằng đúng trong $\mathcal{M}$.

## Định lý

::: corollary cor:cotp-independence (Tính độc lập với ETCS) {lean="none: chương này không có liên kết với Lean"}
Trong $\mathsf{Set}$ có hai mô hình của ETCS, một mô hình thỏa mãn $\sigma_{\mathsf{ICH}}$ và một mô hình thỏa mãn $\neg \sigma_{\mathsf{ICH}}$. Vậy cả $\sigma_{\mathsf{ICH}}$ lẫn $\neg \sigma_{\mathsf{ICH}}$ đều không suy dẫn được từ ETCS.
:::

::: proof
Đặt $B = \mathcal{P}(\mathcal{P}(\mathbb{N}))$, khi đó $\lvert B \rvert = \beth_2 > 2^{\aleph_0}$ (@def:crd-beth). Gọi $\mathcal{E}$ là topos Cohen của $B$ hoặc topos làm sụp, và gọi $P$ là tập sắp thứ tự bộ phận của nó. Trong cả hai trường hợp $\lvert P \rvert \le \beth_2$. Với một bó $F$, đặt $\lVert F \rVert = \sum_{p} \lvert F(p) \rvert$.

*Một phần logic.* Gọi $\mathcal{E}_1$ là phạm trù con đầy đủ của các bó $F$ với $\lVert F \rVert < \beth_\omega$, tức là $\lVert F \rVert \le \beth_n$ với một $n$ nào đó. Nó chứa $1$, và chứa mỗi bó con của một bó thuộc $\mathcal{E}_1$. Nó đóng với các tích, theo @thm:crd-hessenberg. Với các vật tập lũy thừa, bổ đề Yoneda (@thm:yon-lemma) và @thm:shfs-sheafification cho $PF(p) \cong \operatorname{Sub}(\mathbf{a} \mathsf{y} p \times F)$. Một bó con được xác định bởi tập các phần tử của nó, và $\mathbf{a} \mathsf{y} p$ là vật dưới cuối. Vậy $\lvert PF(p) \rvert \le 2^{\lVert F \rVert}$, và $\lVert PF \rVert \le \lvert P \rvert \cdot 2^{\lVert F \rVert} \le \beth_{n+1}$ khi $\lvert P \rvert, \lVert F \rVert \le \beth_n$. Vậy $\mathcal{E}_1$ là một topos, và phép bao hàm của nó vào $\mathcal{E}$ là hàm tử logic. Các ảnh trong $\mathcal{E}$ là các bó con, nên chúng nằm trong $\mathcal{E}_1$, và chúng cũng là các ảnh trong $\mathcal{E}_1$. Vậy một toàn cấu của $\mathcal{E}_1$ là một toàn cấu của $\mathcal{E}$, và nghịch đảo phải của nó trong $\mathcal{E}$ nằm trong $\mathcal{E}_1$. Theo phần 1 của @prop:cotp-constant, một phần tử của $\hat{S}(p)$ là một lớp các cặp $(D, f)$, nên $\lVert \hat{S} \rVert \le \lvert P \rvert \cdot 2^{\lvert P \rvert} \cdot \lvert S \rvert^{\lvert P \rvert}$. Vậy $\hat{\mathbb{N}}$, $\widehat{\mathcal{P}(\mathbb{N})}$, $\hat{B}$ và $\hat{\omega}_1$ nằm trong $\mathcal{E}_1$, và $\hat{\mathbb{N}}$ là một vật số tự nhiên ở đó. Phép bao hàm giữ các giới hạn hữu hạn, các vật tập lũy thừa và các ảnh, và $\forall$ là một bộ cân bằng, như trong chứng minh của @thm:cotp-filterquotient. Vậy nó giữ nghĩa của mỗi công thức. Vậy $\mathsf{ICH}$ hằng đúng trong $\mathcal{E}_1$ khi và chỉ khi nó hằng đúng trong $\mathcal{E}$.

*Một phần nhỏ.* Theo @prop:cum-stage-sizes, $\lvert V_{\omega + \omega} \rvert = \beth_\omega$. Gọi $\mathcal{E}_0 \subseteq \mathcal{E}_1$ là phạm trù con đầy đủ của các bó có các giá trị $F(p)$ là các tập con của $V_{\omega + \omega}$. Các bó của nó tạo thành một tập. Mỗi $F$ trong $\mathcal{E}_1$ đẳng cấu với một bó trong $\mathcal{E}_0$. Hãy chuyển các phần tử dọc theo một đơn ánh từ hợp rời của các $F(p)$ vào $V_{\omega + \omega}$. Vậy $\mathcal{E}_0$ tương đương với $\mathcal{E}_1$. Nó là một topos có tiên đề chọn, có một vật số tự nhiên và có cùng các câu hằng đúng.

*Các mô hình.* $\mathcal{E}_0$ là Boole, nên $\operatorname{Sub}(1)$ là một đại số Boole, và $\{1\}$ nằm trong một siêu lọc $\mathcal{F}$ theo @thm:bool-ultrafilter-lemma. Theo @thm:cotp-well-pointed, $(\mathcal{E}_0)_{\mathcal{F}}$ là một mô hình của ETCS, và nó nhỏ. Theo phần 5 của @thm:cotp-filterquotient, mỗi câu hằng đúng trong $\mathcal{E}_0$ cũng hằng đúng trong nó. Với topos làm sụp, điều này cho một mô hình của $\sigma_{\mathsf{ICH}}$, theo @thm:cotp-ch-holds. Với topos Cohen, nó cho một mô hình của $\neg \sigma_{\mathsf{ICH}}$, theo @thm:cotp-ch-fails. Nếu ETCS suy dẫn được $\sigma_{\mathsf{ICH}}$ hoặc phủ định của nó, thì @thm:fnd-soundness sẽ làm cho câu đó đúng trong cả hai mô hình.
:::

Hệ quả này là một định lý của ZFC về ETCS: ta đã dựng cả hai mô hình trong $\mathsf{Set}$. Nó không nói rằng giả thuyết continuum độc lập với ZFC, vì đó là một mệnh đề về chính lý thuyết ZFC. F9 chứng minh mệnh đề đó bằng forcing trên các mô hình của ZFC. Fourman dựng các mô hình của một lý thuyết tập hợp có quan hệ thuộc bên trong một topos [@fourman1980].

## Bảng đối chiếu

Các chứng minh của chương này đi song song với các chứng minh bằng forcing của F9. Bảng sau cho cách chuyển đổi.

| Forcing trên một mô hình của lý thuyết tập hợp | Các bó trên một tập sắp thứ tự bộ phận |
| --- | --- |
| các tên của các tập mới | các phần tử của các bó tại một điều kiện |
| các điều kiện | các vật của site $P$, các giai đoạn |
| bộ lọc generic | vật con generic, chẳng hạn $g$ của @thm:cotp-generic |
| quan hệ cưỡng bức $p \Vdash \phi$ | thuộc vào nghĩa, @prop:cotp-truth |
| mô hình giá trị Boole trên các tập mở chính quy | topos Boole $\mathsf{Sh}_{\neg\neg}(P)$ |

Trong topos không cần bộ lọc generic nào: vật generic có mặt bên trong topos ngay từ đầu. F3 phát biểu chính giả thuyết này, còn F9 cho các chứng minh bằng forcing, các giới hạn về độ đồng cuối của $2^{\aleph_0}$ và forcing lặp. Mục 12.7 mô tả những gì Lean có về forcing.

::: check chk:cotp-independence
Vì sao các chứng minh của mục này cần một siêu lọc? Điều gì hỏng nếu ta áp dụng @thm:fnd-soundness cho chính topos Cohen?
:::
