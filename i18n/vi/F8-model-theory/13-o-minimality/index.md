---
title: "Cấu trúc o-cực tiểu và phân tích ô"
source: content/F8-model-theory/13-o-minimality/index.md
source_hash: "8fed589c"
translator: agent
reviewed_by: ""
---

Đa thức $x^3 - x$ dương ở đâu? Trên các khoảng $(-1, 0)$ và $(1, \infty)$. Với mỗi đa thức một biến, câu trả lời đều có dạng này: hữu hạn khoảng. Phương trình $\sin x = 0$ có nghiệm ở đâu? Tại vô hạn điểm $k\pi$, và tập các điểm này không chứa khoảng nào. @fig:omin-opening cho thấy hai tập ấy.

::: figure fig:omin-opening {fig=f8-omin-opening width=0.95}
Bên trái: đồ thị của $x^3 - x$, và phần được tô màu trên trục là tập mà ở đó đa thức dương. Bên phải: đồ thị của $\sin x$ và các không điểm của hàm này. Hình vẽ bỏ qua các phần không bị chặn: tập ở bên trái kéo dài tới $+\infty$, còn các không điểm ở bên phải tiếp tục về cả hai phía.
:::

Chương này nghiên cứu các cấu trúc có thứ tự mà trong đó chỉ xuất hiện các tập loại thứ nhất. Một cấu trúc là *o-cực tiểu* nếu mỗi tập con định nghĩa được của đường thẳng của nó là một hợp hữu hạn của các điểm và các khoảng. Điều kiện này chỉ nói về một chiều, nhưng nó chi phối các tập định nghĩa được và các hàm định nghĩa được ở mọi số chiều. Mỗi tập định nghĩa được đều cắt được thành hữu hạn ô có hình dạng đơn giản. Mỗi hàm định nghĩa được đều liên tục trên từng mảnh của một phép cắt như vậy.

Ví dụ chính là một trường sắp thứ tự và đóng thực. Ở đó, các tập định nghĩa được là các tập nửa đại số của Chương 6. Lý thuyết này cũng đúng cho những cấu trúc phong phú hơn, chẳng hạn cho trường số thực với hàm mũ.

Mục 13.2 nêu định nghĩa và các ví dụ. Các Mục 13.3 đến 13.5 dẫn tới định lý chính, phép phân tích thành các ô. Các Mục 13.6 và 13.7 dùng định lý ấy cho các thành phần liên thông, các cận đều, số chiều và đặc trưng Euler. Mục 13.8 phát biểu những gì đã biết về các hàm giải tích, hàm mũ và các điểm hữu tỉ, và Mục 13.9 tính các ô của mặt phẳng bằng một chương trình.

## Mục tiêu

Sau chương này bạn có thể:

1. với nhiều cấu trúc có thứ tự, quyết định xem cấu trúc ấy có là o-cực tiểu hay không;
2. chọn một điểm trong mỗi tập của một họ định nghĩa được bằng một quy tắc định nghĩa được;
3. chứng minh rằng một hàm định nghĩa được một biến chỉ thay đổi dáng điệu hữu hạn lần;
4. cắt không gian $M^n$ thành các ô phù hợp với các tập định nghĩa được cho trước, và chứng minh rằng luôn làm được như vậy;
5. tìm một cận cho số thành phần liên thông trong một họ định nghĩa được;
6. tính số chiều và đặc trưng Euler của một tập định nghĩa được, và dùng chúng để chỉ ra rằng không có song ánh định nghĩa được nào;
7. tính một phép phân tích ô của mặt phẳng cho các đa thức, bằng tay và bằng một chương trình.

## Kiến thức cần có

Từ F2, bạn cần các tập định nghĩa được (@def:dfn-definable, @thm:dfn-automorphism) và các thứ tự trù mật (@def:dfn-dlo, @thm:dfn-dlo-qe). Từ Chương 1, bạn cần mã của các tập định nghĩa được (@def:mstr-elimination-imaginaries, @lem:mstr-codes). Từ Chương 4, bạn cần các nhóm có thứ tự của @def:qelm-doag. Từ Chương 6, bạn cần các trường đóng thực (@thm:rcfm-equivalents, @cor:rcfm-line), và với Mục 13.9, cả định lý Sturm (@thm:rcfm-sturm). Mục 13.9 dùng kết thức (@def:splf-resultant), đa thức nguyên bản (@def:pring-primitive) và bổ đề Gauss (@thm:pring-gauss-lemma). Một chứng minh trong Mục 13.2 dùng nhóm con tâm hóa (@def:act-centralizer). Từ N1, bạn cần cận trên nhỏ nhất và các hàm liên tục trên đường thẳng.
