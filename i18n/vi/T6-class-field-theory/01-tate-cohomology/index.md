---
title: "Đối đồng điều Tate"
source: content/T6-class-field-theory/01-tate-cohomology/index.md
source_hash: "259c4bd7"
translator: agent
reviewed_by: ""
---

Cho một nhóm hữu hạn $G$ tác động lên một nhóm abel $M$. Tổng $N_G = \sum_{g \in G} g$ ánh xạ $M$ vào nhóm các phần tử bất động $M^G$, và nó triệt tiêu mọi phần tử $gm - m$. Vậy nó cho một ánh xạ từ nhóm đối bất biến $M_G$ vào nhóm bất biến $M^G$. Đồng điều kết thúc ở bên trái với $M_G$, và đối đồng điều bắt đầu ở bên phải với $M^G$. Trong chương này ta nối hai dãy tại ánh xạ này, và được một dãy duy nhất các nhóm $\widehat{H}^q(G, M)$ với mọi $q \in \mathbb{Z}$. @fig:tcoh-complete cho thấy giải thức thực hiện việc nối.

::: figure fig:tcoh-complete {fig=t6-tcoh-complete width=0.95}
Giải thức đầy đủ của $\mathbb{Z}$ trên $\mathbb{Z}[G]$. Bên trái là một giải thức tự do $P$, và bên phải là đối ngẫu $P^*$ của nó. Ánh xạ bổ sung $\varepsilon$ và đối ngẫu $\varepsilon^*$ của nó nối hai nửa qua $\mathbb{Z}$. Sau khi ta áp dụng $\operatorname{Hom}_G(-, M)$, ánh xạ ở giữa trở thành chuẩn $N_G$, với hạt nhân và đối hạt nhân cho $\widehat{H}^{-1}$ và $\widehat{H}^0$.
:::

Các nhóm mới trùng với các nhóm cũ ở các bậc $q \geq 1$ và $q \leq -2$, nhưng chúng có hai tính chất mới. Thứ nhất, một dãy khớp ngắn các môđun cho một dãy khớp dài duy nhất, vô hạn về cả hai phía. Thứ hai, một môđun có dạng $\mathbb{Z}[G] \otimes A$ hoàn toàn không có đối đồng điều Tate, ở bất kỳ bậc nào. Với hai sự kiện này ta di chuyển giữa các bậc: mỗi khẳng định ở một bậc cho một khẳng định ở mọi bậc.

Lý thuyết trường lớp cần đúng điều này. Theo định lý cơ sở chuẩn tắc, nhóm cộng của một mở rộng Galois là một môđun như vậy. Với một nhóm cyclic, các nhóm lặp lại với chu kỳ $2$, và một con số duy nhất, thương Herbrand, so sánh hai nhóm còn lại. Chương kết thúc bằng một phép thử cho phép bạn chứng minh $\widehat{H}^q = 0$ với mọi $q$ từ hai nhóm, $H^1$ và $H^2$. Chương 2 dùng phép thử này cho định lý Tate về tích cup.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $\widehat{H}^0$ và $\widehat{H}^{-1}$ từ ánh xạ chuẩn, và dùng dãy khớp nối hai nhóm này;
- dựng một giải thức đầy đủ, và tìm $\widehat{H}^q(G, M)$ ở mỗi bậc từ giải thức đó hoặc bằng một chương trình;
- dịch chuyển số chiều bằng các môđun $I_G$ và $J_G$, và dùng việc các môđun cảm sinh không có đối đồng điều Tate;
- tính ánh xạ hạn chế, ánh xạ đối hạn chế và đồng cấu chuyển (transfer) ở các bậc thấp bằng các đại diện của lớp kề;
- dùng tính tuần hoàn của một nhóm cyclic và thương Herbrand để tìm cấp của một nhóm đối đồng điều;
- quyết định xem một môđun có tầm thường về đối đồng điều hay không từ các nhóm $H^1$ và $H^2$ của nó.

## Kiến thức cần có

Bạn cần đối đồng điều và đồng điều của nhóm từ A10. Đó là các định nghĩa bằng một giải thức (@def:grco-cohomology, @def:grco-homology, @eq:grco-resolution), giải thức bar (@thm:grco-bar) và nhóm đồng điều thứ nhất (@prop:grco-h1-homology). Đó cũng là ánh xạ hạn chế, ánh xạ đối hạn chế và bổ đề Shapiro (@thm:grco-shapiro, @thm:grco-cor-res), và các nhóm cyclic (@thm:grco-cyclic). Từ các chương trước của A10 bạn cần dãy khớp dài (@thm:lexh-long-exact, @prop:lexh-natural), bổ đề con rắn (@thm:chcx-snake) và định lý so sánh (@thm:resl-comparison). Mục 5 dùng dãy nâng và hạn chế (@cor:grss-inflation-restriction). Từ A5 bạn cần bổ đề Dedekind về các đặc trưng (@thm:ftgt-dedekind), và từ A3 các nhóm con Sylow (@thm:syl-first) và dãy của một $p$-nhóm (@prop:jh-p-group-series).

Trong chương này $G$ là một nhóm hữu hạn, và một $G$-môđun là một môđun trái trên vành nhóm $\mathbb{Z}[G]$. Ta giữ các quy ước của A10. Với một phức $P$ các $G$-môđun, $P \otimes_G M$ dùng tác động phải $pg = g^{-1}p$, và vi phân của $\operatorname{Hom}_G(P, M)$ là $f \mapsto f d$, không có dấu. Chữ $\delta$ luôn chỉ một đồng cấu nối của các phức này. Ta viết $\varepsilon\colon \mathbb{Z}[G] \to \mathbb{Z}$ cho ánh xạ bổ sung, $I_G$ cho hạt nhân của nó, $M^G$ cho nhóm bất biến và $M_G = M/I_GM$ cho nhóm đối bất biến. Một nhóm con luôn được viết là $H$, và $[G : H]$ là chỉ số của nó. Chữ $h$ chỉ một phần tử của $H$, trừ trong Mục 7, nơi $h(M)$ là thương Herbrand.
