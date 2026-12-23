---
title: "Tính phẳng"
source: content/A7-commutative-algebra/12-flatness/index.md
source_hash: "8a178f6c"
translator: agent
reviewed_by: ""
---

Một đồng cấu vành $A \to B$ cho một họ các vành, đó là các thớ $B \otimes_A k(\mathfrak{p})$, mỗi iđêan nguyên tố $\mathfrak{p}$ của $A$ ứng với một thớ. Các đường cong $xy = t$ tạo thành một họ như vậy trên đường thẳng $t$. Với $t \ne 0$ đường cong là một hypebol, và tại $t = 0$ nó là một cặp đường thẳng, vẫn là một đường cong (@fig:flt-opening). Trong phép nổ mặt phẳng tại gốc tọa độ, các thớ là các điểm, cho đến khi một thớ là cả một đường thẳng. Hình vẽ cho thấy một bản đồ, với các thớ rỗng trên $(0, b)$ khi $b \neq 0$. Điều kiện nào đặt lên $A \to B$ thì cho phép họ thứ nhất và loại trừ họ thứ hai?

::: figure fig:flt-opening {fig=a7-flt-opening width=0.95}
Bên trái: các đường cong $xy = t$ với $t = -1$ (nét đứt), $t = 0$ (nét đậm) và $t = 1$ (nét mảnh). Mọi thành viên của họ đều là đường cong. Bên phải: mặt phẳng $(x, u)$ với ánh xạ $(x, u) \mapsto (x, xu)$. Đường thẳng đậm $x = 0$ là thớ trên gốc tọa độ, và thớ trên $(1, 1)$ là một chấm duy nhất.
:::

Điều kiện đó là $B$ là một $A$-môđun phẳng: phép lấy tích tensor với $B$ bảo toàn các ánh xạ đơn ánh. Chương này kiểm tra tính phẳng bằng các iđêan và bằng các phương trình tuyến tính, và chứng tỏ rằng một môđun có trình bày hữu hạn là phẳng đúng khi nó tự do địa phương. Sau đó chương chuyển sang các đồng cấu vành. Một đồng cấu phẳng có tính đi xuống, và chiều của không gian toàn phần bằng tổng các chiều của đáy và của thớ. Điều này giải quyết trường hợp đẳng thức mà Chương 7 để ngỏ.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra tính phẳng của một môđun bằng các iđêan của vành, và bằng các hệ thức tuyến tính của môđun;
- quyết định khi nào một môđun có trình bày hữu hạn là phẳng, bằng tính tự do địa phương và bằng các iđêan Fitting của nó;
- phân biệt các đồng cấu phẳng với các đồng cấu phẳng trung thành, và chứng minh rằng một đồng cấu địa phương phẳng là toàn ánh trên các phổ;
- chứng minh tính đi xuống cho các đồng cấu phẳng, và tính chiều bằng $\dim B = \dim A + \dim B/\mathfrak{m}B$;
- chứng tỏ rằng đầy đủ hóa của một vành Noether là phẳng trên vành ấy;
- quyết định tính phẳng trên một miền iđêan chính bằng xoắn, và kiểm tra điều đó trên các họ đường cong.

## Kiến thức cần có

Từ A6 bạn cần [[tensor-product-modules|tích tensor]] và tính khớp phải của nó (Chương 5), cùng các [[flat-module|môđun phẳng]], [[injective-module|môđun nội xạ]] và [[character-module|môđun đặc trưng]] (Chương 7). Bạn cũng cần các [[projective-module|môđun xạ ảnh]] (Chương 3), các [[fitting-ideal|iđêan Fitting]] (Chương 8) và bổ đề Nakayama (Chương 12). @exr:flt-local-criterion dùng các môđun có độ dài hữu hạn (Chương 9). Từ A4 bạn cần các môđun không xoắn và dạng chuẩn Smith (Chương 9). Từ cuốn sách này bạn cần [[prime-spectrum|phổ]] (Chương 1), cùng [[ring-localization|địa phương hóa]], các [[local-property|tính chất địa phương]] và các [[ring-map-fibre|thớ]] (Chương 2). Các mục sau dùng [[going-down|tính đi xuống]] (Chương 5), bất đẳng thức cho các thớ (Chương 7) và [[adic-completion|đầy đủ hóa]] (Chương 8). Một ví dụ dùng [[hilbert-polynomial|đa thức Hilbert]] (Chương 9), và một chứng minh dùng các miền Dedekind (Chương 10).
