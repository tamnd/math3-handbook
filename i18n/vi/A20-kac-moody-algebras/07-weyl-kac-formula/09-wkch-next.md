---
title: "Những gì đã biết"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/09-wkch-next.md
source_hash: "ee6a228b"
translator: agent
reviewed_by: ""
---

Với một ma trận không đối xứng hóa được, công thức đặc trưng đã được biết cho một đại số lớn hơn $\mathfrak{g}(A)$ và cho các môđun trọng cao nhất khả tích lớn nhất của đại số đó. Đại số này có phải là $\mathfrak{g}(A)$ hay không, và các môđun này có đơn hay không, là các câu hỏi còn mở.

## Các ma trận không đối xứng hóa được

Các chứng minh của ta dùng toán tử Casimir, trong @prop:wkch-linkage và trong @lem:wkch-radical-verma. Toán tử Casimir cần dạng bất biến của Chương 3, và dạng đó cần một ma trận đối xứng hóa được. Với ma trận của @ex:gcmx-not-symmetrizable, các chứng minh này không áp dụng được.

Cho $A$ là một ma trận Cartan suy rộng, và cho $\mathfrak{s}$ là iđêan của $\tilde{\mathfrak{g}}(A)$ sinh bởi các phần tử Serre, như trong @sec:wkch-serre. Đặt $\mathfrak{g}^1 = \tilde{\mathfrak{g}}(A)/\mathfrak{s}$. Vì $\mathfrak{s} \subseteq \mathfrak{r}$, đại số $\mathfrak{g}(A)$ là một thương của $\mathfrak{g}^1$. Đặt
$$ R^1 = \prod_{\alpha \in Q_+ \setminus \{0\}} \big(1 - e^{-\alpha}\big)^{\dim \mathfrak{g}^1_{-\alpha}} . $$
Với $\Lambda \in P_+$ và $m_i = \langle \Lambda, \alpha_i^\vee \rangle$, cho $L^{\max}(\Lambda)$ là $\mathfrak{g}^1$-môđun sinh bởi một vectơ $v$ với các hệ thức $e_i v = 0$, $hv = \langle \Lambda, h \rangle v$ và $f_i^{m_i + 1} v = 0$. Chứng minh của @prop:wkch-relations chỉ ra rằng môđun này khả tích, vì các hệ thức Serre đúng trong $\mathfrak{g}^1$. Mỗi $\mathfrak{g}^1$-môđun trọng cao nhất khả tích có trọng cao nhất $\Lambda$ là một thương của $L^{\max}(\Lambda)$.

::: theorem thm:wkch-kumar-mathieu (Kumar, Mathieu) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng, không nhất thiết đối xứng hóa được, và cho $\Lambda \in P_+$. Khi đó
$$ e^{\rho} R^1 \operatorname{ch} L^{\max}(\Lambda) = \sum_{w \in W} \varepsilon(w)\, e^{w(\Lambda + \rho)} , \qquad e^{\rho} R^1 = \sum_{w \in W} \varepsilon(w)\, e^{w\rho} . $$
:::

Đồng nhất thức thứ hai là đồng nhất thức thứ nhất với $\Lambda = 0$, vì $L^{\max}(0) = \mathbb{C}$. Kumar chứng minh định lý này năm 1987 [@kumar1987, Theorem 3.5]. Ông định nghĩa đại số Kac-Moody bằng các hệ thức Serre, nên đại số của ông là $\mathfrak{g}^1$ của ta. Ông làm việc với nhóm $G$ của đại số này, một nhóm con Borel $B$, và các đa tạp Schubert $X_w$ trong $G/B$ với $w \in W$. Ông chứng minh rằng các đa tạp đó chuẩn tắc, và chứng minh công thức đặc trưng Demazure cho chúng. Định lý được suy ra từ đó.

Mathieu đưa ra một chứng minh thứ hai năm 1988 [@mathieu1988]. Ông cũng lấy đại số với các hệ thức Serre, mà ông gọi là lựa chọn cực đại, và thương khả tích lớn nhất của môđun Verma. Ông chứng minh các định lý triệt tiêu cho đối đồng điều của các phân thớ đường trên các đa tạp Schubert. Từ các định lý đó ông suy ra công thức Demazure, rồi suy ra định lý, nhờ một lập luận của Heckman.

Với $A$ đối xứng hóa được, định lý này chính là @thm:wkch-character-formula: @thm:wkch-gabber-kac cho $\mathfrak{g}^1 = \mathfrak{g}(A)$ và $R^1 = R$, và @prop:wkch-relations cho $L^{\max}(\Lambda) = L(\Lambda)$. Với các ma trận khác, hai câu hỏi vẫn còn mở. Môđun $L^{\max}(\Lambda)$ có đơn không? Có đúng là $\mathfrak{s} = \mathfrak{r}$ không? Kumar và Mathieu đã đặt cả hai câu hỏi, và Kumar nhận xét rằng một câu trả lời khẳng định cho câu thứ nhất sẽ cho một câu trả lời khẳng định cho câu thứ hai. Năm 2019 Marquis gọi câu hỏi thứ hai là hoàn toàn còn mở [@marquis2019], và năm 2022 Khare và Krishna Teja gọi câu thứ nhất là còn mở [@kharekrishnateja2022]. Một bản thảo của Chen, Su và Yang vào tháng 12 năm 2026 khẳng định rằng $\mathfrak{s} = \mathfrak{r}$ với mọi ma trận Cartan suy rộng [@chensuyang2026]. Bản thảo này chưa qua phản biện.

## Công thức dẫn đến đâu

Với một ma trận afin cỡ $n$, đồng nhất thức mẫu thức là một đồng nhất thức giữa các chuỗi theo $n$ biến $e^{-\alpha_1}, \dots, e^{-\alpha_n}$, mỗi biến ứng với một nghiệm đơn. Một sự chuyên biệt hóa cho các chuỗi theo ít biến hơn. Chương 8 đọc đồng nhất thức theo cách này. Với $\widehat{\mathfrak{sl}}_2$, nó là tích ba Jacobi, và với các ma trận afin khác, nó cho các đồng nhất thức Macdonald.

Chương 8 cũng chia các sự chuyên biệt hóa chính ở mức $3$ của $\widehat{\mathfrak{sl}}_2$ cho @eq:wkch-odd-parts. Các thương là các tích trong các đồng nhất thức Rogers-Ramanujan. @exr:wkch-principal-level-three tính các số hạng đầu của một trong các thương đó. Chương 10 viết các đặc trưng của các đại số afin bằng các hàm theta, và tìm xem chúng thay đổi thế nào dưới $\tau \mapsto -1/\tau$.
