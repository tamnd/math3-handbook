---
title: "Phức xích và đồng điều"
source: content/A10-homological-algebra/01-chain-complexes/index.md
source_hash: "cca3e6cf"
translator: agent
reviewed_by: ""
---

Hãy xem đạo hàm như một ánh xạ tuyến tính trên các đa thức một biến. Trên các số hữu tỉ, mọi đa thức đều là đạo hàm của một đa thức, và chỉ các hằng số có đạo hàm $0$. Trên trường $\mathbb{F}_3$ có ba phần tử, đạo hàm của $x^3$ là $3x^2 = 0$, và không đa thức nào có đạo hàm $x^2$. @fig:chcx-derivative cho thấy cả hai trường hợp. Một ánh xạ giữa hai không gian còn nhớ được gì, khi ta đã quên tên của các phần tử?

::: figure fig:chcx-derivative {fig=a10-chcx-derivative width=0.95}
Đạo hàm $x^n \mapsto n x^{n-1}\,dx$ trên các đơn thức. Trái: trên $\mathbb{Q}$ chỉ hằng số $1$ đi đến $0$, và mọi đơn thức ở bên phải đều được đạt tới. Phải: trên $\mathbb{F}_3$ các đơn thức $1, x^3, x^6, \dots$ đi đến $0$, còn $x^2\,dx$, $x^5\,dx$, $x^8\,dx$ và tiếp tục như thế thì không được đạt tới. Các chấm có màu là đối đồng điều.
:::

Một phức là một dãy ánh xạ trong đó hai bước liên tiếp cho $0$. Chương này xây dựng phạm trù các phức trong một phạm trù abel bất kỳ, và hai cách nói rằng một cấu xạ phức không làm mất gì. Cách thứ nhất là một đồng luân, và mọi hàm tử cộng tính đều giữ nó. Cách thứ hai là một đẳng cấu trên đối đồng điều, và nhiều hàm tử phá hủy nó. Khoảng cách giữa hai cách là chủ đề của cuốn sách: các hàm tử dẫn xuất tồn tại là vì nó. Chương này cũng cố định các dấu của cuốn sách, và kết thúc bằng một bảng các dấu đó.

## Mục tiêu

Sau chương này, bạn có thể:

- tính đối đồng điều của một phức, bằng tay và bằng dạng chuẩn Smith;
- chứng minh một bổ đề về biểu đồ trong một phạm trù abel bất kỳ, nhờ phép săn biểu đồ bằng phủ;
- tìm một đồng luân, và dùng đồng luân để chỉ ra rằng một phức co rút được;
- phân biệt một tương đương đồng luân với một tựa đẳng cấu, và nói những hàm tử nào giữ loại nào;
- dịch chuyển và cắt cụt một phức, và viết các vi phân của phức Hom, của tích tensor và của phức toàn phần với dấu đúng;
- chỉ ra từ các hàng của một phức kép rằng phức toàn phần của nó là acyclic, tức là khớp ở mọi bậc.

## Kiến thức cần có

Từ F6, Chương 9, bạn cần [[additive-category|phạm trù cộng tính]] và [[abelian-category|phạm trù abel]] (@def:abc-abelian), và tính khớp trong chúng. Từ A6, Chương 2, bạn cần [[chain-complex|phức xích]] các môđun và [[homology-of-complex|đồng điều]] của chúng (@def:exsq-chain-complex), và từ A6, các Chương 5 và 6, tích tensor của môđun và [[tensor-hom-adjunction|phép liên hợp tensor-Hom]] (@thm:hadj-adjunction). A4, Chương 9 có dạng chuẩn Smith (@thm:snf-smith).
