---
title: Định lý Tychonoff
source: content/G1-topology/09-tychonoff/index.md
source_hash: "86edd39a"
translator: agent
reviewed_by: ""
---

Chương 5 đã chứng minh rằng tích của hai không gian compact là compact, và do đó tích của hữu hạn không gian compact cũng vậy. Chương này chứng minh điều đó cho mọi họ không gian compact, với tập chỉ số bất kỳ. Khi đó tích $[0, 1]^J$ của các bản sao của đoạn đơn vị, mỗi bản sao cho một phần tử của một tập $J$, là compact. @fig:tych-opening cho thấy một tập mở cơ sở của khối lập phương này. Nó ràng buộc hữu hạn tọa độ và để mọi tọa độ khác tự do.

::: figure fig:tych-opening {fig=g1-tych-opening width=0.9}
Một tập mở cơ sở của $[0, 1]^J$, với mỗi tọa độ được vẽ thành một đoạn thẳng đứng. Tập này ràng buộc các tọa độ $j_1$, $j_2$ và $j_3$ vào các khoảng được tô màu và để mọi tọa độ khác tự do. Một điểm của khối lập phương là một hàm trên $J$, được vẽ thành một đường đi qua một giá trị trên mỗi đoạn; đường liền nằm trong tập, còn đường nét đứt thì không.
:::

Với các công cụ của Chương 8, chứng minh rất ngắn. Một siêu lọc trên tích gửi một siêu lọc tới mỗi nhân tử, mỗi siêu lọc này hội tụ, và các giới hạn tạo thành một điểm mà siêu lọc ban đầu hội tụ tới. Tiên đề chọn xuất hiện hai lần, và Kelley đã chứng tỏ rằng không chứng minh nào tránh được nó: định lý Tychonoff kéo theo tiên đề chọn. Các mục cuối dùng định lý này. Chúng chứng minh rằng các khối lập phương Cantor $\{ 0, 1 \}^J$ là compact, và một đồ thị có một cách tô bằng $k$ màu khi mỗi phần hữu hạn của nó có một cách tô như vậy. Sau đó chúng dựng compact hóa lớn nhất của một không gian chính quy hoàn toàn.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định lý Tychonoff, và giải thích tại sao bổ đề ống và tôpô hộp không chứng minh được nó;
- chứng minh nó bằng siêu lọc, và chỉ ra chỗ tiên đề chọn xuất hiện;
- chứng minh bổ đề tiền cơ sở Alexander, và dùng nó để đưa ra một chứng minh thứ hai;
- chứng minh định lý Kelley rằng định lý Tychonoff kéo theo tiên đề chọn;
- dùng tính compact của tích để chứng minh định lý de Bruijn và Erdős và định lý compact của logic;
- dựng compact hóa Stone-Čech của một không gian chính quy hoàn toàn và của $\mathbb{N}$.

## Kiến thức cần có

Từ F3, bạn cần tiên đề chọn, bổ đề Zorn và bổ đề siêu lọc (@def:cho-choice-function, @thm:cho-zorn, @thm:club-ultrafilter-exists). Từ N3, bạn cần tập Cantor và khối lập phương Hilbert (@def:cpt-cantor-set, @prop:cpt-cantor-digits, @def:cpt-hilbert-cube). Từ các Chương 3 và 5, bạn cần tôpô tích, bổ đề ống và tính compact qua các tập đóng (@def:spq-product, @def:spq-box, @thm:tcpt-tube, @thm:tcpt-finite-product, @thm:tcpt-fip, @thm:tcpt-homeomorphism). Từ các Chương 7 và 8, bạn cần phép nhúng vào một khối lập phương và tính compact qua siêu lọc (@thm:ury-cube-embedding, @prop:fil-image-ultrafilter, @thm:fil-compact-ultrafilters).
