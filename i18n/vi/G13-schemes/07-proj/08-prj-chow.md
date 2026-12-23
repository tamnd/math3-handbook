---
title: "Riêng mà không xạ ảnh"
source: content/G13-schemes/07-proj/08-prj-chow.md
source_hash: "624bc1ef"
translator: agent
reviewed_by: ""
---

## Các cấu xạ tựa xạ ảnh

Một lược đồ afin kiểu hữu hạn trên một trường nói chung không phải là xạ ảnh, nhưng nó là một phần mở của một lược đồ xạ ảnh.

::: definition def:prj-quasi-projective (Cấu xạ tựa xạ ảnh) {lean="none: định nghĩa dùng các cấu xạ xạ ảnh, mà thư viện này chưa phát biểu"}
Một cấu xạ $X \to S$ là một **cấu xạ tựa xạ ảnh** nếu với một $n \ge 0$ nào đó, nó là hợp thành của một phép nhúng tựa compact $X \to \mathbb{P}^n_S$ và phép chiếu.
:::

Nếu $S$ là Noether địa phương thì $\mathbb{P}^n_S$ cũng vậy, và mọi phép nhúng vào nó đều tựa compact. Trong trường hợp tổng quát, điều kiện này là cần: nhờ nó, một cấu xạ tựa xạ ảnh là tách và có kiểu hữu hạn. Một lược đồ $\operatorname{Spec} A[t_1, \dots, t_n]/J$ là tựa xạ ảnh trên $A$, nhờ $\mathbb{A}^n_A = D_+(x_0) \subseteq \mathbb{P}^n_A$.

::: proposition prop:prj-quasi-proper (Tựa xạ ảnh và riêng) {lean="none: phát biểu dùng các cấu xạ tựa xạ ảnh, mà thư viện này chưa phát biểu"}
Một cấu xạ $X \to S$ là xạ ảnh khi và chỉ khi nó là tựa xạ ảnh và riêng.
:::

::: proof
Một cấu xạ xạ ảnh là riêng theo @thm:prj-projective-proper, và các phép nhúng đóng là tựa compact. Ngược lại, cho $i : X \to \mathbb{P}^n_S$ là một phép nhúng trên $S$ với $X$ riêng trên $S$. Vì $\mathbb{P}^n_S$ là tách trên $S$, cấu xạ $i$ là riêng (@prop:vlc-proper-rules), nên $i(X)$ là đóng. Theo định nghĩa, $i$ là một phép nhúng đóng vào một tập mở $U$, tiếp theo là phép bao hàm của $U$. Các tập $U$ và $\mathbb{P}^n_S \setminus i(X)$ tạo thành một phủ mở, và $i$ là một phép nhúng đóng trên cả hai tập. Vậy $i$ là một phép nhúng đóng.
:::

## Bổ đề Chow

Có phải mọi cấu xạ riêng đều là xạ ảnh không? Không, nhưng sau khi thay đổi $X$ trên một tập đóng không có điểm trong thì câu trả lời là có. Đây là **bổ đề Chow**.

::: theorem thm:prj-chow (Bổ đề Chow) {lean="none: stated here, not proved"}
Cho $S$ là một lược đồ Noether và $X \to S$ là một cấu xạ tách kiểu hữu hạn. Khi đó có một lược đồ $X'$ tựa xạ ảnh trên $S$, một $S$-cấu xạ riêng toàn ánh $\pi : X' \to X$ và một tập mở trù mật $U \subseteq X$ với $\pi^{-1}(U) \cong U$. Nếu $X$ riêng trên $S$ thì $X'$ xạ ảnh trên $S$.
:::

Ta không chứng minh trường hợp tổng quát, xem [@grothendieck1961a, Theorem 5.6.1] và [@stacksproject2026, Tag 0200]. Câu cuối suy ra từ các câu khác theo @prop:prj-quasi-proper, vì khi đó $X' \to X \to S$ là riêng. @exr:prj-chow cho chứng minh với $X$ nguyên. Ý tưởng là phủ $X$ bằng hữu hạn tập mở tựa xạ ảnh trên $S$, nhúng giao của chúng vào tích của các không gian xạ ảnh, rồi lấy bao đóng. Cách dùng bổ đề luôn như nhau: chứng minh một phát biểu cho các cấu xạ xạ ảnh bằng các tọa độ, rồi chuyển nó sang $X$ dọc theo $\pi$.

## Ví dụ của Hironaka

::: example ex:prj-hironaka (Một lược đồ riêng mà không xạ ảnh)
Cho $k$ là đóng đại số và $P = \mathbb{P}^3_k$. Lấy hai đường cônic trơn $C_1$ và $C_2$ trong $P$ gặp nhau tại đúng hai điểm $p_1$ và $p_2$, với các tiếp tuyến khác nhau ở đó.

*Cách dựng.* Trên $P \setminus \{p_2\}$, trước hết ta nổ $C_1$, rồi nổ biến đổi ngặt của $C_2$. Trên $P \setminus \{p_1\}$, trước hết ta nổ $C_2$, rồi nổ biến đổi ngặt của $C_1$. Trên $P \setminus \{p_1, p_2\}$, các đường cong rời nhau, và thứ tự không có ảnh hưởng gì. Vậy hai phần dán thành một lược đồ $X$ trên $P$. Nó là riêng trên $P$, vì tính chất này có tính địa phương trên $P$ (@prop:vlc-proper-rules) và các phép nổ theo các iđêan kiểu hữu hạn là riêng. Vậy $X$ là riêng trên $k$.

*Các đường cong.* Thớ của $X$ trên một điểm tổng quát của $C_i$ là một đường thẳng xạ ảnh $L_i$. Trên $p_1$, mặt nằm trên $C_1$ xuất hiện trước, và sau đó việc nổ $C_2$ thay đổi một điểm của thớ của nó. Vậy nếu một điểm của $C_1$ chuyển động đến $p_1$ thì đường thẳng $L_1$ chuyển động đến hợp của một đường thẳng $M_1$ và một đường thẳng của họ $L_2$. Trên $p_2$ các vai trò được đổi cho nhau, và $L_2$ chuyển động đến hợp của một đường thẳng $M_2$ và một đường thẳng của họ $L_1$ (@fig:prj-hironaka).

*Mâu thuẫn.* Giả sử $X$ là một lược đồ con đóng của một $\mathbb{P}^N_k$ nào đó. Khi đó mỗi đường cong trong $X$ có một bậc, là một số nguyên dương. Bậc không thay đổi trong một họ như vậy, nên
$$ \deg L_1 = \deg M_1 + \deg L_2 , \qquad \deg L_2 = \deg M_2 + \deg L_1 . $$ {#eq:prj-hironaka}
Lấy tổng ta được $\deg M_1 + \deg M_2 = 0$, và điều này không thể xảy ra.
:::

::: figure fig:prj-hironaka {fig=g13-prj-hironaka width=0.95}
Trái: các đường cong $C_1$ và $C_2$ trong $\mathbb{P}^3$, với thứ tự của các phép nổ tại mỗi điểm. Phải: các đường thẳng trên chúng. Tại $p_1$, đường thẳng $L_1$ vỡ thành $M_1$ và một đường thẳng của họ $L_2$. Tại $p_2$, đường thẳng $L_2$ vỡ thành $M_2$ và một đường thẳng của họ $L_1$.
:::

Đây là một bức tranh chứ không phải một chứng minh. Ta chưa chứng minh rằng bậc là hằng số trong hai họ, và ta chưa tính các thớ trên $p_1$ và $p_2$. Ví dụ này là của Hironaka [@hironaka1962]. Một biến thể với ba đường thẳng thay cho hai đường cônic là @exr:vspc-hironaka trong G7. Ở đó các mảnh được tính, và các bậc có được từ các phân thớ đường. Cách dựng với hai đường cônic cũng có trong chương về tính phẳng của [@vakil2025].

Người ta có thể chứng tỏ rằng $X \to P$ là xạ ảnh trên mỗi tập mở afin đủ nhỏ của $P$. Chứng minh dùng các phân thớ đường dồi dào, xuất hiện trong Chương 9. Nếu $X \to P$ là xạ ảnh thì $X$ sẽ là xạ ảnh trên $k$ theo @prop:prj-segre. Vậy “xạ ảnh” không có tính địa phương trên đích, còn “riêng” thì có. Đối với “tựa xạ ảnh”, điều này được nói trong [@grothendieck1961a, Definition 5.3.1].

::: check chk:prj-chow
1. Cấu xạ $\mathbb{P}^1_k \setminus \{0\} \to \operatorname{Spec} k$ có tựa xạ ảnh không? Nó có xạ ảnh không?
2. Cho $X$ là riêng trên $k$ và cho $U \subseteq X$ là một lược đồ con mở xạ ảnh trên $k$. Giả sử $X$ liên thông và $U$ khác rỗng. Khi đó $U$ là gì?
3. Trong @thm:prj-chow, bạn có thể lấy gì làm $X'$ nếu $X$ là tựa xạ ảnh trên $S$?
4. Giả sử ta nổ $C_1$ trước trên toàn bộ $P$. Khi đó phương trình nào trong hai phương trình @eq:prj-hironaka là sai, và cái gì thay cho nó?
:::
