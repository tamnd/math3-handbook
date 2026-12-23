---
title: "Proj và các cấu xạ xạ ảnh"
source: content/G13-schemes/07-proj/index.md
source_hash: "2a109878"
translator: agent
reviewed_by: ""
---

Cặp $(2/3, 5/7)$ là một điểm của mặt phẳng afin trên $\mathbb{Q}$. Nó không phải là một điểm trên $\mathbb{Z}$, và mẫu số chung không giúp được gì, vì một bội của cặp này là một điểm khác. Trong đường thẳng xạ ảnh, cặp $(2/3 : 5/7)$ chỉ là một tỉ số. Ta được phép nhân với $21$, và điểm này là $(14 : 15)$, với các tọa độ nguyên. Điều này cũng đúng với mỗi điểm hữu tỉ của $\mathbb{P}^n$ (@fig:prj-opening) và với mỗi nghiệm của các phương trình thuần nhất.

::: figure fig:prj-opening {fig=g13-prj-opening width=0.95}
Đây là $24$ điểm của $\mathbb{P}^1(\mathbb{Q})$ có vectơ nguyên thủy với các thành phần có giá trị tuyệt đối không quá $4$. Mỗi điểm là một đường thẳng qua gốc tọa độ, và ta đánh dấu một trong hai vectơ nguyên thủy của nó. Các chấm nhỏ là các vectơ nguyên không được đánh dấu. Chúng là $0$ và các bội của những vectơ được đánh dấu.
:::

Vậy các phương trình thuần nhất trên một vành xác định các lược đồ không mất điểm nào tại bất kỳ số nguyên tố nào. Chương này dựng các lược đồ ấy. Đầu vào là một vành phân bậc $S_\bullet$, chẳng hạn $\mathbb{Z}[x, y, z]/(x^2 + y^2 - z^2)$. Đầu ra là một lược đồ $\operatorname{Proj} S_\bullet$. Các điểm của nó là các iđêan nguyên tố thuần nhất, và các hàm của nó, về mặt địa phương, là các phân thức có tử và mẫu cùng bậc. Một vành phân bậc nói lên tất cả những điều này cùng một lúc, và ta không phải dán $n + 1$ mảnh bằng tay mỗi lần.

Kết quả chính là các lược đồ con đóng của $\mathbb{P}^n_S$ là riêng trên $S$. Ta chứng minh nó hai lần. Chứng minh thứ nhất đã biết từ Chương 6: nó cho một điểm chuyển động và lấy giới hạn của điểm ấy. Chứng minh thứ hai khử các tọa độ, và cũng cho các phương trình của ảnh của một tập đóng. Sau đó ta dùng một loại vành phân bậc khác, tổng các lũy thừa của một iđêan. Proj của nó là một phép nổ, bây giờ là phép nổ một lược đồ con đóng bất kỳ chứ không chỉ một điểm. Ở cuối chương, một đa tạp ba chiều cho thấy một lược đồ riêng không nhất thiết là xạ ảnh.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các mảnh của $\operatorname{Proj} S_\bullet$ và các vành của chúng, cả khi các tọa độ có trọng số;
- quyết định xem hai iđêan thuần nhất có xác định cùng một lược đồ con đóng hay không;
- lấy các thớ và các phép đổi cơ sở của một lược đồ cho bởi các phương trình thuần nhất;
- chứng minh bằng hai cách rằng không gian xạ ảnh là riêng, và tìm các phương trình cho ảnh của một tập đóng;
- nhúng tích của các lược đồ xạ ảnh vào một không gian xạ ảnh;
- tính các mảnh của một phép nổ, ước ngoại lệ của nó và một biến đổi ngặt;
- phát biểu bổ đề Chow, và nói vì sao đa tạp ba chiều của Hironaka là riêng mà không xạ ảnh;
- tính một phép bão hòa bằng các cơ sở Gröbner.

## Kiến thức cần có

Bạn cần các Chương 3 đến 6 của cuốn sách này. Các kết quả được dùng nhiều nhất là các mảnh của không gian xạ ảnh (@def:schm-projective-space) và tiêu chuẩn định giá (@thm:vlc-proper). Bạn cũng cần các lược đồ con đóng, phép đổi cơ sở (Chương 4) và các cấu xạ hữu hạn (Chương 5). Từ A7 bạn cần các [[graded-ring|vành phân bậc]] và các [[homogeneous-ideal|iđêan thuần nhất]] (@sec:hsam-graded), các đại số Rees (@def:acmp-rees-algebra) và phép khử (@thm:grob-elimination). Các Chương 3 và 9 của G7 trình bày các đa tạp đầy đủ và các phép nổ tại điểm. Ta không dùng các bó môđun hay các phân thớ đường. Chúng xuất hiện trong các Chương 8 và 9.
