---
title: Bổ đề Urysohn và định lý mở rộng Tietze
source: content/G1-topology/07-urysohn-tietze/index.md
source_hash: "01a21253"
translator: agent
reviewed_by: ""
---

Trên một không gian mêtric, một công thức cho ta một hàm liên tục bằng $0$ trên một tập đóng và bằng $1$ trên một tập đóng khác. Một không gian chuẩn tắc không có khoảng cách, nhưng vẫn có những hàm như vậy. @fig:ury-opening cho thấy một hàm như thế, dựng trên một lưới điểm ảnh bằng phương pháp của chương này: sắc độ đi từ trắng trên đĩa $A$ đến sắc đậm nhất quanh tập $B$.

::: figure fig:ury-opening {fig=g1-ury-opening width=0.95}
Một hàm $f$ với $f = 0$ trên một đĩa $A$ và $f = 1$ trên một tập $B$ gồm một đĩa nhỏ và một vành, từ chương trình của @alg:ury-dyadic ở độ sâu $3$. Mỗi điểm ảnh có sắc độ ứng với giá trị $k/8$ của nó, từ trắng cho $0$ đến sắc đậm nhất cho $1$. Tập $B$ có màu xám. Hai điểm ảnh kề nhau khác nhau nhiều nhất $1/8$.
:::

Bổ đề Urysohn nói rằng trong một không gian chuẩn tắc, hai tập đóng rời nhau có một hàm như vậy. Nó biến việc tách các tập bằng tập mở thành việc tách bằng hàm, và như vậy đưa giải tích thực vào tôpô đại cương. Ba kết quả trong chương này suy ra từ nó. Định lý Tietze mở rộng các hàm thực liên tục từ một tập đóng ra toàn không gian. Phân hoạch đơn vị cắt một hàm thành các mảnh sống trên các tập của một phủ mở hữu hạn, và chúng đặt mỗi đa tạp compact vào một $\mathbb{R}^N$ nào đó. Các không gian chính quy hoàn toàn, nơi các điểm và tập đóng có hàm tách chúng, chính là các không gian con của các khối lập phương $[0, 1]^J$.

## Mục tiêu

Sau chương này bạn có thể:

- dựng một hàm liên tục từ một họ lồng nhau các tập mở được đánh chỉ số bởi các số hữu tỉ nhị phân;
- chứng minh bổ đề Urysohn và mệnh đề đảo của nó;
- mở rộng các hàm liên tục bị chặn và không bị chặn từ các tập đóng của một không gian chuẩn tắc;
- dựng một phân hoạch đơn vị cho một phủ mở hữu hạn của một không gian chuẩn tắc, và dùng nó để nhúng một đa tạp compact vào $\mathbb{R}^N$;
- xếp một không gian vào thứ bậc khả mêtric, chuẩn tắc, chính quy hoàn toàn, chính quy, Hausdorff, với một ví dụ ở mỗi bậc.

## Kiến thức cần có

Từ N3 bạn cần hàm $d(x, A)/(d(x, A) + d(x, B))$ của một không gian mêtric và chứng minh định lý Tietze cho không gian mêtric (@prop:mcont-urysohn, @exr:mcont-tietze). Từ F3 bạn cần bản số $\mathfrak{c}$ cho một bài tập (@prop:crd-continuum). Từ Chương 1 đến 6 bạn cần bao đóng, tính liên tục tại một điểm, phép kiểm tra qua tiền cơ sở, bổ đề dán, phép nhúng, tích, không gian Hausdorff compact và không gian chuẩn tắc (@def:tsp-closure, @def:tmap-continuous-at, @prop:tmap-subbasis-test, @thm:tmap-pasting, @def:tmap-embedding, @def:spq-product, @thm:tcpt-homeomorphism, @def:sax-normal, @prop:sax-regular-nbhd).
