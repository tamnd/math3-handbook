---
title: "Tiên đề nội hàm nói về mọi tập"
source: content/F13-proof-theory/12-beyond-predicativity/07-impd-pi11.md
source_hash: "c68b4010"
translator: agent
reviewed_by: ""
---

Lý thuyết $\mathsf{ID}_1$ có các điểm bất động nhỏ nhất dưới dạng những ký hiệu mới. Trong số học bậc hai, ta có thể *định nghĩa* chúng. Mục này nối hai cách nhìn ấy với nhau và đi thêm một bước nữa, đến $\Pi^1_1\text{-}\mathsf{CA}_0$ (@def:soar-pi-one-one). Trừ bước đầu tiên, các kết quả của mục được lấy từ tài liệu và không được chứng minh ở đây.

## Một định nghĩa và nhiều định nghĩa

Cho $A(P, x)$ là một công thức dương. Cách nhìn từ bên ngoài ở @eq:impd-outside là công thức
$$ \forall Z \, \bigl( \forall y \, ( A(Z, y) \rightarrow y \in Z ) \rightarrow x \in Z \bigr) . $$ {#eq:impd-pi11-fixed}
Đó là một công thức $\Pi^1_1$. Vậy **tiên đề nội hàm Π¹₁** cho ta tập $I$ gồm mọi $x$ có tính chất này. Tập này đóng. Nếu $A(I, x)$ đúng và $Z$ là một tập đóng thì $I \subseteq Z$, nên $A(Z, x)$ đúng vì $A$ dương, và $x \in Z$. Tập $I$ cũng là tập con của mỗi *tập* đóng. Nếu một công thức $F$ định nghĩa một tập thì lược đồ @eq:impd-id-least đúng đối với $F$. Ở đây điều này đúng với mọi công thức của $\mathsf{ID}_1$: chúng không có lượng từ trên các tập, nên $\{ x : F(x) \}$ tồn tại theo tiên đề nội hàm số học.

Một lần dùng [[pi11-comprehension|tiên đề nội hàm Π¹₁]] không có tham số cho ta một định nghĩa quy nạp. Thật ra, lý thuyết chỉ có tiên đề nội hàm cho các công thức $\Pi^1_1$ không có tham số không chứng minh được điều gì về các tập $I_A$ ngoài những điều mà $\mathsf{ID}_1$ đã chứng minh được [@freund2022, Định lý 4.5]. Với các tham số, ta có thể đi tiếp. Tập $I$ có thể xuất hiện trong công thức kế tiếp $A_2(P, x)$, và điểm bất động của công thức ấy có thể xuất hiện trong $A_3$. Với mỗi số $n$, ta được một lý thuyết $\mathsf{ID}_n$ gồm $n$ định nghĩa, trong đó mỗi định nghĩa có thể dùng các tập đứng trước nó. Gọi $\mathsf{ID}_{< \omega}$ là hợp của tất cả các lý thuyết này.

::: theorem thm:impd-pi11 (Số thứ tự của Π¹₁-CA₀) {lean="none: phát biểu không kèm chứng minh"}
Hai lý thuyết $\Pi^1_1\text{-}\mathsf{CA}_0$ và $\mathsf{ID}_{< \omega}$ có cùng số thứ tự chứng minh là $\psi_0(\Omega_\omega)$.
:::

Đây là một phần của Định lý 5.13 trong bài tổng quan [@rathjensieg2024], và nó không được chứng minh ở đây. Số thứ tự này cần thêm tên. Đặt $\Omega_1 = \Omega$, gọi $\Omega_{n + 1}$ là số thứ tự đầu tiên có lực lượng lớn hơn lực lượng của $\Omega_n$, và gọi $\Omega_\omega$ là giới hạn của chúng. Bây giờ các quy tắc có mọi số thứ tự này làm ký hiệu, và với mỗi $\Omega_n$ có một hàm thu gọn mà các giá trị đều ở dưới $\Omega_n$. Hàm ứng với $\Omega_1$ là $\psi_0$, còn bài tổng quan viết là $\psi_{\Omega_1}$. Đến $\alpha = \varepsilon_{\Omega + 1}$, hàm này là hàm $\psi$ của ta, như ta đã thấy trong @sec:impd-upper. Ở đó, những cái tên chỉ dùng một ký hiệu $\Omega$ đã hết, nhưng $\Omega_2$ lớn hơn, và ta có thể tiếp tục đi lên.

## Cây với các khe hở

Có định lý nào về những đối tượng hữu hạn mà $\Pi^1_1\text{-}\mathsf{CA}_0$ không chứng minh được không? Đối với $\mathsf{ATR}_0$, đó là định lý Kruskal (@sec:pdic-kruskal). H. Friedman tìm ra một định lý mạnh hơn. Bây giờ các cây có nhãn, và một phép nhúng phải tôn trọng các nhãn ấy ngay cả ở những nút mà nó bỏ qua.

Cho $N \ge 1$. Ta lấy các cây hữu hạn có gốc mà các nút mang nhãn thuộc $\{ 0, \dots, N - 1 \}$. Các con của một nút không có thứ tự. *Tính nhúng được có khe hở* $S \trianglelefteq T$ được định nghĩa bằng đệ quy [@freund2022, Định nghĩa 2.2]. Nó đúng trong hai trường hợp:

1. hai gốc có cùng nhãn, và có thể đưa các cây con tại các nút con của $S$ đến những cây con *khác nhau* tại các nút con của $T$ sao cho $S_i \trianglelefteq T_j$ với mỗi $S_i$ và ảnh $T_j$ của nó;
2. nhãn của gốc của $S$ không lớn hơn nhãn của gốc của $T$, và $S \trianglelefteq T_i$ với một cây con $T_i$ nào đó tại một nút con của $T$.

Với $N = 1$, đây là @lem:pdic-embedding-children. Nói chung, trường hợp 2 đặt một điều kiện cho mỗi nút của $T$ mà ta đi qua trên đường. Nhãn của nút ấy không được nhỏ hơn nhãn của nút mà ta còn phải đặt.

::: example ex:impd-gap (Một khe hở quá thấp)
Cho $S$ là đường đi có các nhãn 1, 1 kể từ gốc, và cho $T$ là đường đi có các nhãn 1, 0, 1. Nếu ta chỉ đòi hỏi các nhãn bằng nhau thì $S$ nhúng được: gốc vào gốc, và lá vào lá. Nhưng $S \trianglelefteq T$ là sai. Trong trường hợp 1, ta sẽ cần nhúng cây chỉ gồm một nút mang nhãn 1 vào đường đi 0, 1. Nhãn của hai gốc khác nhau, và trong trường hợp 2 ta sẽ cần $1 \le 0$. Trong trường hợp 2 cho chính $S$, ta sẽ cần nhúng $S$ vào đường đi 0, 1, và điều này không được, vì cùng lý do.

Nếu nhãn ở giữa của $T$ là 1 thì $S \trianglelefteq T$ đúng.
:::

*Định lý có khe hở* nói: với mỗi $N$, các cây này cùng với $\trianglelefteq$ là một tựa thứ tự tốt. Vậy mỗi dãy vô hạn các cây đều có $i < j$ với $T_i \trianglelefteq T_j$. Định lý này là của Friedman, và có một chứng minh trong [@freund2022, Định lý 2.6]. Ba điều sau đây không được chứng minh ở đây.

- Với từng $N$ riêng lẻ, $\Pi^1_1\text{-}\mathsf{CA}_0$ chứng minh định lý cho $N$ [@freund2022, Nhận xét 2.7].
- Lý thuyết ấy không chứng minh định lý cho mọi $N$ cùng một lúc. Đây là một kết quả của Friedman [@freund2022, Nhận xét 2.7]. Simpson đã viết kết quả này ra thành bài [@simpson1985].
- Nếu chỉ có tiên đề nội hàm cho các công thức $\Pi^1_1$ *không có* tham số thì $N = 2$ đã là quá nhiều [@freund2022, Hệ quả 7.4]. Lý do là số thứ tự của chương này: ta có thể viết các ký hiệu số thứ tự của @sec:impd-notation, theo dạng của Freund, thành các cây có nhãn 0 và 1.

Giới hạn này cũng đúng đối với một định lý của N. Robertson và P. Seymour: mỗi dãy vô hạn các đồ thị hữu hạn đều có $i < j$ sao cho $G_i$ là một minor của $G_j$, tức là nhận được từ $G_j$ bằng cách xóa nút, xóa cạnh và co cạnh. Friedman, Robertson và Seymour đã chỉ ra rằng $\Pi^1_1\text{-}\mathsf{CA}_0$ không chứng minh định lý này [@friedmanrobertsonseymour1987]. Điều này cũng không được chứng minh ở đây [@freund2022, Nhận xét 2.7].

::: check chk:impd-pi11

1. Trong bước nào của lập luận cho @eq:impd-pi11-fixed ta đã dùng giả thiết $A$ là dương?
2. Cho $S$ là đường đi có các nhãn 0, 1 và $T$ là đường đi có các nhãn 0, 1, 0, 1. Có phải $S \trianglelefteq T$ không? Nếu thay $T$ bằng đường đi 0, 0, 1 thì sao?
3. “Với mỗi $N$, lý thuyết chứng minh định lý cho $N$, nhưng nó không chứng minh định lý cho mọi $N$.” Vì sao đây không phải là một mâu thuẫn?
:::
