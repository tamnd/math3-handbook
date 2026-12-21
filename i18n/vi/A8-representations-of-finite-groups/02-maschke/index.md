---
title: "Định lý Maschke"
source: content/A8-representations-of-finite-groups/02-maschke/index.md
source_hash: "9a60127a"
translator: agent
reviewed_by: ""
---

Phép đổi chỗ $s(x, y) = (y, x)$ của $\mathbb{R}^2$ giữ nguyên đường chéo $y = x$, và nó cũng giữ nguyên đường thẳng $y = -x$. Vậy mặt phẳng tách thành hai đường thẳng mà phép đổi chỗ giữ nguyên. Phép trượt $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ của @sec:rgal-small, trên $\mathbb{F}_2$, giữ nguyên đường thẳng của $e_1$ và di chuyển hai đường thẳng còn lại (@fig:msk-opening). Cả hai đều là biểu diễn của nhóm $C_2$ cấp $2$ trên một mặt phẳng. Vì sao biểu diễn thứ nhất tách thành hai đường thẳng còn biểu diễn thứ hai thì không?

::: figure fig:msk-opening {fig=a8-msk-opening width=0.95}
Bên trái: phép trượt $A$ trên bốn điểm của $\mathbb{F}_2^2$. Nó giữ nguyên đường thẳng $\{00, 10\}$ và đổi chỗ hai đường thẳng $\{00, 01\}$ và $\{00, 11\}$, nên đường thẳng bất biến không có phần bù bất biến. Bên phải: phép đổi chỗ $s$ của $\mathbb{R}^2$ giữ nguyên các đường thẳng $y = x$ và $y = -x$. Điểm $\bar{\pi}v$ là trung điểm của $v$ và $sv$, và nó nằm trên đường chéo.
:::

Chương này trả lời câu hỏi đó bằng định lý Maschke. Nếu đặc số của $k$ không chia hết $|G|$, thì mỗi biểu diễn con có một phần bù bất biến, và mỗi biểu diễn là tổng trực tiếp của các biểu diễn bất khả quy. Chứng minh lấy một phép chiếu bất kỳ lên biểu diễn con và lấy trung bình của nó trên nhóm. Cùng phép lấy trung bình ấy cho ta các vectơ mà nhóm giữ nguyên. Trên $\mathbb{C}$, nó cho một tích trong mà nhóm bảo toàn, nên mọi biểu diễn đều là unita. Sau đó ta tách một biểu diễn thành các thành phần đẳng hình của nó, chứng minh rằng biểu diễn chính quy chứa mỗi biểu diễn bất khả quy với số lần bằng bậc của biểu diễn đó, và xem các câu trả lời thay đổi thế nào theo trường.

## Mục tiêu

Sau chương này, bạn có thể:

- lấy trung bình một phép chiếu trên một nhóm hữu hạn để tìm một phần bù bất biến, và giải thích vì sao cách này thất bại khi đặc số chia hết $|G|$;
- chứng minh định lý Maschke và mệnh đề đảo của nó, và suy ra rằng $k[G]$ là một vành nửa đơn;
- tính $\dim V^G$ từ các vết bằng phần tử lấy trung bình;
- dựng một tích trong bất biến, làm cho một biểu diễn trở thành unita, và chứng minh rằng mỗi $\rho(g)$ chéo hóa được trên $\mathbb{C}$;
- tìm các thành phần đẳng hình, và tìm các bội dưới dạng số chiều của các không gian ánh xạ đan xen;
- chứng minh rằng $\mathbb{C}[G]$ chứa mỗi biểu diễn bất khả quy $W$ đúng $\dim W$ lần, và viết biến đổi Fourier của $C_n$ và của $S_3$;
- nói được với những trường nào thì $k[S_3]$ là nửa đơn.

## Kiến thức cần có

Từ Chương 1, bạn cần [[subrepresentation|các biểu diễn con]], [[intertwining-map|ánh xạ đan xen]], [[invariant-vectors|vectơ bất biến]] và [[regular-representation|biểu diễn chính quy]], cùng bộ từ điển giữa biểu diễn và môđun. Từ A6, bạn cần [[semisimple-module|các môđun nửa đơn]], [[isotypic-component|các thành phần đẳng hình]] và [[schur-lemma|bổ đề Schur]] (Chương 10), và [[artin-wedderburn-theorem|định lý Artin-Wedderburn]] cho đại số nhóm (Chương 11). Từ A2, bạn cần [[hermitian-inner-product|tích trong Hermite]], [[unitary-operator|ma trận unita]] và [[discrete-fourier-transform|biến đổi Fourier rời rạc]] (Chương 8), và [[minimal-polynomial|đa thức tối tiểu]] (Chương 5). Từ A3, bạn cần [[burnside-lemma|bổ đề Burnside]] (Chương 4), và từ A4 bạn cần [[idempotent-element|các phần tử lũy đẳng]] và [[module-of-operator|môđun của một toán tử]].
