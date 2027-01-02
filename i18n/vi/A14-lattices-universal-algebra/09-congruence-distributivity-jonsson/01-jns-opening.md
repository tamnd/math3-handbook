---
title: "Các đa tạp phủ đa tạp các dàn phân phối"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/01-jns-opening.md
source_hash: "e4fe05ba"
translator: agent
reviewed_by: ""
---

Các dàn lập thành một đa tạp, và các dàn phân phối cũng vậy. Nhiều đa tạp khác nằm giữa chúng, chẳng hạn đa tạp các dàn môđula. Ta sắp thứ tự các đa tạp dàn theo quan hệ bao hàm. Giao của một tập bất kỳ các đa tạp lại là một đa tạp. Thật vậy, giả sử mỗi lớp $\mathcal{K}_j$ đóng đối với một toán tử $\mathsf{O}$. Khi đó $\mathsf{O}(\bigcap_j \mathcal{K}_j) \subseteq \mathsf{O}(\mathcal{K}_j) \subseteq \mathcal{K}_j$ với mỗi $j$, nên $\bigcap_j \mathcal{K}_j$ đóng đối với $\mathsf{O}$. Hội của hai đa tạp $\mathcal{V}_1$ và $\mathcal{V}_2$ là $\mathsf{V}(\mathcal{V}_1 \cup \mathcal{V}_2)$, theo @thm:hsp-tarski. Chương này tìm đáy của thứ tự này.

Đa tạp dàn nhỏ nhất là *đa tạp tầm thường*, tức là lớp các dàn có một phần tử. Nó đóng đối với $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$, và dàn có một phần tử nằm trong mọi đa tạp, như là tích rỗng. Cho $\mathcal{W}$ là một đa tạp dàn có một thành viên $L$ có nhiều hơn một phần tử. Lấy $u \ne v$ trong $L$. Khi đó $u \wedge v \ne u \vee v$, vì $u \wedge v = u \vee v$ buộc $u = v$. Vậy $\{u \wedge v, u \vee v\}$ là một dàn con của $L$ đẳng cấu với xích $\mathbf{2}$. Do đó $\mathbf{2} \in \mathsf{S}(\mathcal{W}) = \mathcal{W}$, và $\mathsf{V}(\mathbf{2}) \subseteq \mathcal{W}$.

Vậy mỗi đa tạp dàn hoặc là tầm thường, hoặc chứa $\mathsf{V}(\mathbf{2})$. Nói cách khác, $\mathsf{V}(\mathbf{2})$ *phủ* đa tạp tầm thường: nó nằm trên đa tạp tầm thường, và không có đa tạp nào nằm thực sự giữa hai đa tạp đó. @sec:jns-lattice-varieties chứng minh rằng $\mathsf{V}(\mathbf{2})$ là đa tạp các dàn phân phối.

Cái gì nằm ngay trên $\mathsf{V}(\mathbf{2})$? Cho $\mathcal{W}$ là một đa tạp dàn có một thành viên $L$ không phân phối. Theo tiêu chuẩn Birkhoff (@thm:mdi-birkhoff-criterion), $L$ có một dàn con đẳng cấu với $M_3$ hoặc với $N_5$. Vậy $\mathcal{W}$ chứa $\mathsf{V}(M_3)$ hoặc $\mathsf{V}(N_5)$. Hai đa tạp này là các ứng viên cho các đa tạp phủ $\mathsf{V}(\mathbf{2})$.

Để chứng minh rằng $\mathsf{V}(N_5)$ phủ $\mathsf{V}(\mathbf{2})$, ta phải biết mọi thành viên của $\mathsf{V}(N_5)$, và lớp này chứa các dàn rất lớn. Chương 6 làm cho công việc này nhỏ hơn. Theo @thm:alc-birkhoff-subdirect, mỗi đại số là một tích trực tiếp con của các đại số bất khả quy trực tiếp con. Các thừa số này là các đại số thương của đại số đó, nên chúng nằm trong mỗi đa tạp chứa đại số đó. Vậy các thành viên bất khả quy trực tiếp con của một đa tạp xác định đa tạp đó, và câu hỏi trở thành: những dàn bất khả quy trực tiếp con nào nằm trong $\mathsf{V}(N_5)$?

Các ứng viên trong $\mathsf{HS}(N_5)$ dễ liệt kê. Một ảnh đồng cấu của một dàn con của $N_5$ có nhiều nhất năm phần tử. Phần khó là chứng minh rằng $\mathsf{V}(N_5) = \mathsf{HSP}(N_5)$ không có thành viên bất khả quy trực tiếp con nào khác. Toán tử $\mathsf{P}$ là nguồn gốc của khó khăn này. Bổ đề Jónsson, định lý chính của chương này, loại bỏ khó khăn đó. Bổ đề cần một tính chất của dàn: dàn tương đẳng của mọi dàn là phân phối.

Kế hoạch của chương như sau. @sec:jns-cd-varieties chứng minh đặc trưng của Jónsson cho các đa tạp có tương đẳng phân phối bằng các hạng thức, và chứng minh rằng các dàn lập thành một đa tạp như thế. @sec:jns-ultraproducts xây dựng các siêu tích của các đại số, và @sec:jns-jonsson-lemma dùng chúng để chứng minh bổ đề Jónsson. @sec:jns-lattice-varieties tìm các đa tạp phủ $\mathsf{V}(\mathbf{2})$. Các mục cuối thêm các tương đẳng giao hoán với nhau (@sec:jns-arithmetical) và nghiên cứu các phép toán hạng thức của các đại số hữu hạn (@sec:jns-baker-pixley, @sec:jns-primal).

::: check chk:jns-opening

1. Chứng minh rằng $\{0, a, c, 1\}$ là một dàn con của $N_5$, và dàn con đó đẳng cấu với $\mathbf{2} \times \mathbf{2}$.
2. Cho $\mathcal{V}_1$ và $\mathcal{V}_2$ là các đa tạp. $\mathcal{V}_1 \cup \mathcal{V}_2$ có luôn là một đa tạp không?
:::
