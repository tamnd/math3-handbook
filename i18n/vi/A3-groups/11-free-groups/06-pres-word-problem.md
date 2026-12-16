---
title: Bài toán từ
source: content/A3-groups/11-free-groups/06-pres-word-problem.md
source_hash: "6c4de72e"
translator: agent
reviewed_by: ""
---

Một phép trình bày mô tả một nhóm bằng hữu hạn ký hiệu. Khi đó bạn có tính toán được trong nhóm không? Câu hỏi đầu tiên là một từ cho trước có bằng $e$ hay không. Dehn đặt ra câu hỏi này vào năm 1911, cùng với hai câu hỏi liên quan, cho các nhóm xuất hiện trong tô pô [@dehn1911].

::: definition def:pres-word-problem
Cho $G = \langle S \mid R \rangle$ với $S$ và $R$ hữu hạn. *Bài toán từ* cho phép trình bày đòi hỏi một thuật toán nhận vào một từ $w$ trong $S$ và quyết định $w = e$ trong $G$ hay không, tức là $w \in \langle\langle R \rangle\rangle$ hay không.
:::

Hai từ $u$ và $v$ bằng nhau trong $G$ đúng khi $u v^{-1} = e$. Vậy một thuật toán cho bài toán từ cũng quyết định được sự bằng nhau.

## Các nhóm mà bài toán giải được

*Nhóm tự do.* Trong $F(S)$, một từ bằng $e$ đúng khi dạng rút gọn của nó là từ rỗng, theo @thm:pres-reduced-unique. Thuật toán ngăn xếp của @alg:pres-reduce quyết định điều này trong thời gian tỉ lệ với độ dài của $w$.

*Nhóm abel tự do.* Nhóm $\langle a, b \mid a b a^{-1} b^{-1} \rangle$ đẳng cấu với $\mathbb{Z}^2$ theo @prop:pres-z2, với $a \mapsto (1, 0)$ và $b \mapsto (0, 1)$. Một từ bằng $e$ đúng khi tổng các số mũ của $a$ trong nó bằng 0 và tổng các số mũ của $b$ bằng 0. Ví dụ, $a b^2 a^{-1} b^{-2} = e$, nhưng $a b a b^{-1} \neq e$.

*Nhóm hữu hạn.* Giả sử bạn biết rằng $G$ hữu hạn. Chạy phương pháp Todd-Coxeter trên nhóm con $\{e\}$. Nó dừng theo nhận xét sau @alg:pres-todd-coxeter, và bảng của nó có một hàng cho mỗi phần tử của $G$. Hàng 1 là phần tử đơn vị, và một từ $w$ bằng $e$ đúng khi đường đi của $w$ từ hàng 1 quay về hàng 1. Hàm `Trace` trong gói `toddcoxeter` đi theo một đường đi như vậy. Với $\langle a, b \mid a^2, b^3, (ab)^3 \rangle \cong A_4$, từ $(ab^{-1})^3$ quay về hàng 1 còn $(ab)^2$ thì không.

Trường hợp hữu hạn có một lỗ hổng: phương pháp không cho câu trả lời nào cho tới khi nó dừng, và không phải lúc nào bạn cũng biết trước được nó có dừng hay không.

## Các nhóm mà bài toán không giải được

::: theorem thm:pres-novikov-boone (Định lý Novikov-Boone)
Có một phép trình bày hữu hạn $\langle S \mid R \rangle$ có bài toán từ không giải được: không có thuật toán nào quyết định được, với mọi từ $w$ trong $S$, $w = e$ hay không.
:::

Novikov chứng minh điều này năm 1955, và Boone chứng minh nó một cách độc lập [@boone1959]. Cả hai cách dựng đều mã hóa bài toán dừng của máy Turing vào các hệ thức, và ta không trình bày chúng ở đây. Adian năm 1955 và Rabin năm 1958 đã chứng minh một kết quả liên quan: không có thuật toán nào quyết định được một phép trình bày hữu hạn có cho nhóm tầm thường hay không.

Kết quả này giới hạn phương pháp Todd-Coxeter. Với mỗi phép trình bày hữu hạn của nhóm tầm thường, việc liệt kê trên $\{e\}$ đều dừng. Giả sử có một hàm tính được nào đó của độ dài phép trình bày chặn trên số hàng mà phương pháp định nghĩa. Khi đó bạn có thể quyết định tính tầm thường: chạy phương pháp tới cận đó, và kiểm tra xem có còn lại đúng một hàng không. Vậy không có cận nào như thế, và nhóm tầm thường của @sec:pres-presentations với 12 hàng của nó chỉ là một ví dụ nhẹ nhàng.

## Bện

Một bện trên ba sợi nối ba điểm ở trên với ba điểm ở dưới bằng ba sợi dây đi xuống mà không quay ngược lên. @fig:pres-braids vẽ hai bện. Bạn có thể di chuyển các sợi mà không cắt chúng và không cho sợi này xuyên qua sợi kia, và hai bện là như nhau khi bện này di chuyển được thành bện kia. Hai bện hợp thành bằng cách đặt bện thứ nhất chồng lên trên bện thứ hai.

Gọi $\sigma_1$ là bện trong đó sợi ở vị trí 1 bắt chéo lên trên sợi ở vị trí 2, và $\sigma_2$ là bện tương tự cho các vị trí 2 và 3. @fig:pres-braids cho thấy $\sigma_1 \sigma_2 \sigma_1$ và $\sigma_2 \sigma_1 \sigma_2$ là cùng một bện: trong cả hai, cùng các cặp sợi bắt chéo nhau với cùng sợi nằm trên. Artin đã chỉ ra vào năm 1925 rằng đây là hệ thức duy nhất bạn cần [@artin1925]. Nhóm bện trên ba sợi là
$$ B_3 = \langle \sigma_1, \sigma_2 \mid \sigma_1 \sigma_2 \sigma_1 = \sigma_2 \sigma_1 \sigma_2 \rangle . $$ {#eq:pres-braid-group}

::: figure fig:pres-braids {fig=a3-pres-braids width=0.9}
Hệ thức bện. (a) Bện $\sigma_1 \sigma_2 \sigma_1$, đọc từ trên xuống dưới. (b) Bện $\sigma_2 \sigma_1 \sigma_2$. Trong cả hai, sợi 1 bắt chéo lên trên các sợi 2 và 3, và sợi 2 bắt chéo lên trên sợi 3. Mỗi sợi giữ nguyên một màu.
:::

Hai đồng cấu từ định lý von Dyck cho thấy $B_3$ chứa những gì.

1. *Lên $S_3$.* Ánh xạ $\sigma_1 \mapsto (1\ 2)$, $\sigma_2 \mapsto (2\ 3)$ tôn trọng hệ thức, vì cả hai vế đều đi tới $(1\ 3)$. Nó ghi lại nơi mỗi sợi kết thúc. Nếu bạn thêm các hệ thức $\sigma_1^2 = \sigma_2^2 = e$, bạn được $\langle a, b \mid a^2, b^2, (ab)^3 \rangle \cong S_3$ (@exr:pres-two-reflections).
2. *Lên $\mathbb{Z}$.* Ánh xạ $\sigma_1, \sigma_2 \mapsto 1$ tôn trọng hệ thức, vì cả hai vế đều có ba chữ cái. Nó đếm các chỗ bắt chéo có tính dấu. Vậy $\sigma_1^m \mapsto m$, và $\sigma_1$ có cấp vô hạn trong $B_3$.

Bài toán từ cho các nhóm bện là giải được, và đã biết những thuật toán nhanh cho nó. Vậy $B_3$ là một nhóm vô hạn mà trong đó bạn tính toán được, trong khi phương pháp Todd-Coxeter không bao giờ dừng đối với nó.

::: check chk:pres-word-problem
1. Quyết định $a b a^{-1} b^{-1} a b^{-1} a^{-1} b = e$ trong $F_2$ hay không, và trong $\mathbb{Z}^2$ hay không.
2. Chứng minh rằng $\sigma_1 \sigma_2 \neq \sigma_2 \sigma_1$ trong $B_3$.
3. Chứng minh rằng $(\sigma_1 \sigma_2)^3$ và $(\sigma_1 \sigma_2 \sigma_1)^2$ có cùng ảnh trong $S_3$ và trong $\mathbb{Z}$.
:::
