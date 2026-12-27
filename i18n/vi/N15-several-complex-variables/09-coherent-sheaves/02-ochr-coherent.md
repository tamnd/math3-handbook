---
title: "Bó các môđun"
source: content/N15-several-complex-variables/09-coherent-sheaves/02-ochr-coherent.md
source_hash: "869cf8d4"
translator: agent
reviewed_by: ""
---

Một [[sheaf|bó]] và các [[stalk|thớ]] của nó được định nghĩa trong F6 (@def:shv-sheaf, @def:shv-stalk). Cho $X$ là một không gian tôpô và $\mathcal{A}$ là một bó vành giao hoán trên $X$. Trong hầu hết các trường hợp, $X$ là một đa tạp phức và $\mathcal{A} = \mathcal{O}_X$. Ta phát biểu các định nghĩa cho $\mathcal{A}$ tổng quát, vì ta cần chúng cho cả các hàm trơn và các không gian phức.

Một *bó các $\mathcal{A}$-môđun* là một bó nhóm abel $\mathcal{F}$ sao cho mỗi $\mathcal{F}(U)$ là một môđun trên $\mathcal{A}(U)$, và các ánh xạ thu hẹp bảo toàn các tích. Khi đó thớ $\mathcal{F}_x$ là một môđun trên vành $\mathcal{A}_x$. Một đồng cấu $\mathcal{F} \to \mathcal{G}$ là một cấu xạ bó tuyến tính trên $\mathcal{A}(U)$ với mỗi $U$. Hạt nhân, ảnh và đối hạt nhân của đồng cấu này là các bó các $\mathcal{A}$-môđun. Một dãy các bó là khớp khi và chỉ khi nó khớp trên mỗi thớ (@thm:shv-abelian). Tổng của $p$ bản sao của $\mathcal{A}$ là $\mathcal{A}^p$, với các lát cắt $e_1, \dots, e_p$, và $\mathcal{A}_U$ là thu hẹp của $\mathcal{A}$ về một tập mở $U$.

*Từ “sinh ra” có nghĩa là gì.* Các lát cắt $s_1, \dots, s_p \in \mathcal{F}(U)$ *sinh ra* $\mathcal{F}$ trên $U$ nếu với mỗi $x \in U$, các mầm của chúng sinh ra môđun $\mathcal{F}_x$ trên $\mathcal{A}_x$. Nói cách khác, đồng cấu $\mathcal{A}_U^p \to \mathcal{F}|_U$ với $e_i \mapsto s_i$ là một cấu xạ bó toàn ánh. Vậy mỗi lát cắt $s$ của $\mathcal{F}$ trên một tập mở $V \subseteq U$ là một tổ hợp $\sum_i a_is_i$ ở gần mỗi điểm của $V$. Lát cắt $s$ không nhất thiết là một tổ hợp như vậy trên toàn bộ $V$: một cấu xạ bó toàn ánh không nhất thiết là toàn ánh trên các lát cắt trên $V$. Dãy mũ là một ví dụ (@prop:shv-exponential).

::: definition def:ochr-relations (Kiểu hữu hạn và các quan hệ) {lean="none: dựa trên def:shv-sheaf"}
Cho $\mathcal{F}$ là một bó các $\mathcal{A}$-môđun trên $X$.

1. Bó $\mathcal{F}$ có *kiểu hữu hạn* nếu mỗi điểm của $X$ có một lân cận mở $U$ và hữu hạn lát cắt trong $\mathcal{F}(U)$ sinh ra $\mathcal{F}$ trên $U$.
2. Cho $s_1, \dots, s_p \in \mathcal{F}(U)$. Khi đó **bó các quan hệ** $\mathcal{R}(s_1, \dots, s_p)$ là bó con của $\mathcal{A}_U^p$ với
$$ \mathcal{R}(s_1, \dots, s_p)(V) = \Bigl\{ (a_1, \dots, a_p) \in \mathcal{A}(V)^p : \sum_i a_is_i = 0 \text{ trong } \mathcal{F}(V) \Bigr\} $$ {#eq:ochr-relations}
với mỗi tập mở $V \subseteq U$.
:::

Bó các quan hệ là hạt nhân của đồng cấu $\mathcal{A}_U^p \to \mathcal{F}|_U$, $e_i \mapsto s_i$. Vậy thớ của bó này tại $x$ là môđun các quan hệ giữa các mầm của các $s_i$ tại $x$.

::: definition def:ochr-coherent (Bó mạch lạc) {lean="none: dựa trên def:ochr-relations"}
Một bó các $\mathcal{A}$-môđun $\mathcal{F}$ là *mạch lạc* nếu bó này có hai tính chất sau.

1. Bó $\mathcal{F}$ có kiểu hữu hạn.
2. Với mỗi tập mở $U \subseteq X$ và với hữu hạn lát cắt bất kỳ $s_1, \dots, s_p \in \mathcal{F}(U)$, bó $\mathcal{R}(s_1, \dots, s_p)$ trên $U$ có kiểu hữu hạn.

Một **bó giải tích mạch lạc** trên một đa tạp phức $X$ là một bó mạch lạc các $\mathcal{O}_X$-môđun.
:::

Cả hai tính chất đều có tính địa phương. Nếu mỗi điểm của $X$ có một lân cận mở mà trên đó $\mathcal{F}$ mạch lạc, thì $\mathcal{F}$ mạch lạc.

Cho $\mathcal{F}$ là một bó mạch lạc và $a \in X$. Ở gần $a$ có các phần tử sinh $s_1, \dots, s_p$ của $\mathcal{F}$, và ở gần $a$ có các phần tử sinh $m_1, \dots, m_q$ của bó các quan hệ giữa chúng. Vậy trên một lân cận mở $U$ nào đó của $a$, ta có một dãy khớp

$$ \mathcal{A}_U^q \xrightarrow{\ M\ } \mathcal{A}_U^p \longrightarrow \mathcal{F}|_U \longrightarrow 0 . $$ {#eq:ochr-presentation}

Ở đây $M$ là một ma trận có các phần tử thuộc $\mathcal{A}(U)$ và có các cột $m_1, \dots, m_q$. Vậy ở gần mỗi điểm, một bó mạch lạc là đối hạt nhân của một ma trận. Theo @cor:ochr-calculus, điều ngược lại đúng với $\mathcal{A} = \mathcal{O}$.

Chỉ riêng tính chất thứ nhất đã có một hệ quả mạnh. Hữu hạn mầm tại một điểm quyết định bó trong cả một lân cận.

::: lemma lem:ochr-near (Các phần tử sinh tại một điểm cũng sinh ra bó ở gần điểm đó) {lean="none: dựa trên def:ochr-relations"}
Cho $\mathcal{F}$ là một bó các $\mathcal{A}$-môđun và $a \in X$.

1. Giả sử $\mathcal{F}$ có kiểu hữu hạn, và cho $s_1, \dots, s_p$ là các lát cắt của $\mathcal{F}$ ở gần $a$ có các mầm sinh ra $\mathcal{F}_a$. Khi đó $s_1, \dots, s_p$ sinh ra $\mathcal{F}$ trên một lân cận của $a$.
2. Giả sử $\mathcal{F}$ có kiểu hữu hạn và $\mathcal{F}_a = 0$. Khi đó $\mathcal{F} = 0$ ở gần $a$.
3. Cho $\mathcal{G}$ và $\mathcal{H}$ là các bó con của $\mathcal{F}$, và giả sử $\mathcal{G}$ có kiểu hữu hạn. Nếu $\mathcal{G}_a \subseteq \mathcal{H}_a$, thì $\mathcal{G} \subseteq \mathcal{H}$ ở gần $a$. Vậy nếu cả hai có kiểu hữu hạn và $\mathcal{G}_a = \mathcal{H}_a$, thì $\mathcal{G} = \mathcal{H}$ ở gần $a$.
:::

::: proof
1. Cho $t_1, \dots, t_m$ sinh ra $\mathcal{F}$ trên một lân cận của $a$. Tại $a$, ta có $t_j = \sum_i a_{ji}s_i$ với các mầm $a_{ji} \in \mathcal{A}_a$. Đây là hữu hạn đẳng thức giữa các mầm. Vậy các $a_{ji}$ là các lát cắt ở gần $a$, và tất cả các đẳng thức đúng trên một lân cận chung $U$ của $a$. Tại $x \in U$, các mầm của các $s_i$ sinh ra các mầm của các $t_j$, và do đó sinh ra $\mathcal{F}_x$.
2. Đây là phần 1 với $p = 0$.
3. Cho $t_1, \dots, t_m$ sinh ra $\mathcal{G}$ ở gần $a$. Các mầm của chúng tại $a$ thuộc $\mathcal{H}_a$, nên các $t_j$ là các lát cắt của $\mathcal{H}$ trên một lân cận của $a$. Trong lân cận này, $\mathcal{G}_x \subseteq \mathcal{H}_x$ với mỗi $x$. Đối với khẳng định cuối cùng, ta dùng cả hai bao hàm.
:::

Ba ví dụ sau cho thấy điều gì có thể không đúng.

::: example ex:ochr-not-coherent (Ba bó không mạch lạc)
1. *Không có kiểu hữu hạn.* Với tập mở $U \subseteq \mathbb{C}$, gọi $\mathcal{F}(U)$ là tập mọi $f \in \mathcal{O}(U)$ mà bằng $0$ ở gần $0$ nếu $0 \in U$. Đây là một bó con của $\mathcal{O}$ với $\mathcal{F}_0 = 0$ và $\mathcal{F}_x = \mathcal{O}_x$ với $x \ne 0$. Nếu $\mathcal{F}$ có kiểu hữu hạn, thì $\mathcal{F} = 0$ ở gần $0$ theo phần 2 của @lem:ochr-near. Nhưng $\mathcal{F}_x \ne 0$ với $x \ne 0$.
2. *Có kiểu hữu hạn, nhưng các quan hệ xấu.* Đặt $\mathcal{G} = \mathcal{O}/\mathcal{F}$ với bó $\mathcal{F}$ của phần 1. Lớp $s$ của $1$ sinh ra $\mathcal{G}$. Các quan hệ của $s$ là các hàm $h$ với $hs = 0$, nên $\mathcal{R}(s) = \mathcal{F}$. Bó này không có kiểu hữu hạn. Vậy tính chất thứ hai trong @def:ochr-coherent không suy ra được từ tính chất thứ nhất. Thớ $\mathcal{G}_0$ là $\mathcal{O}_0$, và mọi thớ khác bằng $0$.
3. *Các hàm trơn.* Gọi $\mathcal{E}$ là bó các hàm trơn trên $\mathbb{R}$, xem như một bó các môđun trên chính nó. Bó này được sinh bởi $1$. Cho $\varphi$ là hàm trong @ex:ochr-smooth. Nếu $\mathcal{R}(\varphi)$ có kiểu hữu hạn, thì thớ $J$ của bó này tại $0$ hữu hạn sinh. Vậy $\mathcal{E}$ không mạch lạc.
:::

::: check chk:ochr-coherent
1. Cho $\mathcal{F}$ là bó trong phần 1 của @ex:ochr-not-coherent. Danh sách rỗng sinh ra $\mathcal{F}_0$. Danh sách này có sinh ra $\mathcal{F}$ ở gần $0$ không? Vì sao điều đó không mâu thuẫn với phần 1 của @lem:ochr-near?
2. Cho $\mathcal{G} = \mathcal{O}/z\mathcal{O}$ trên $\mathbb{C}$. Tìm các thớ của bó này, một phần tử sinh $s$ và bó $\mathcal{R}(s)$.
:::
