---
title: "Các định lý hữu hạn và triệt tiêu của Serre"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/index.md
source_hash: "1a49ec69"
translator: agent
reviewed_by: ""
---

Lấy hai đường thẳng $L_1$ và $L_2$ trong $\mathbb{P}^3$ không cắt nhau, và gọi $X$ là hợp của chúng. Hàm $f$ có giá trị $0$ trên $L_1$ và giá trị $1$ trên $L_2$ được xác định trên cả $X$ (@fig:sfin-skew). Hàm này có phải là thu hẹp của một dạng trên $\mathbb{P}^3$ không?

::: figure fig:sfin-skew {fig=g14-sfin-skew width=0.6}
Hai đường thẳng chéo nhau và hàm $f$ trên hợp của chúng. Không có hằng số nào trên $\mathbb{P}^3$ có thu hẹp là $f$.
:::

Câu trả lời là “không”: một dạng bậc $0$ là một hằng số. Nhưng giả sử $L_1$ là đường thẳng $x_0 = x_1 = 0$ và $L_2$ là đường thẳng $x_2 = x_3 = 0$. Khi đó tích $x_0f$ bằng $0$ trên $L_1$ và bằng $x_0$ trên $L_2$, nên tích này là thu hẹp của $x_0$. Còn $x_2f$ bằng $0$ trên cả hai đường thẳng. Sau khi nhân với một tọa độ bất kỳ, trở ngại không còn nữa. Ta sẽ thấy rằng $f$ cho ta khoảng hở duy nhất: ở mỗi bậc $m \neq 0$, mọi lát cắt trên $X$ đều là thu hẹp của các dạng.

Điều này xảy ra với mọi lược đồ con đóng $X$ của $\mathbb{P}^n$. Ở mỗi bậc, các lát cắt không phải là thu hẹp của dạng nào chỉ chiếm hữu hạn chiều, và ở mọi bậc đủ lớn thì không có lát cắt nào như vậy. Với $n \geq 2$, khoảng hở ở bậc $m$ là một nhóm đối đồng điều $H^1(\mathcal{I}(m))$. Lý do là một định lý của Serre về mọi bó mạch lạc $\mathcal{F}$ trên các lược đồ xạ ảnh: các nhóm $H^i(\mathcal{F})$ là hữu hạn sinh, và $H^i(\mathcal{F}(m)) = 0$ với $i > 0$ và mọi $m$ đủ lớn.

Trong chương này ta chứng minh định lý đó và sử dụng nó. Định lý biến các bó mạch lạc thành các môđun phân bậc, nhận ra các bó dồi dào, và dẫn tới tính hữu hạn cho mọi cấu xạ riêng. Vì các nhóm là hữu hạn sinh, ta có thể định nghĩa đặc trưng Euler và giống số học. Ở cuối chương, ta hỏi $m$ phải lớn đến mức nào, và một con số duy nhất trả lời câu hỏi này cho mọi $i$ cùng một lúc.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh tính hữu hạn và sự triệt tiêu đối với các bó mạch lạc trên các lược đồ xạ ảnh bằng quy nạp lùi theo bậc;
- chuyển qua lại giữa các bó mạch lạc và các môđun phân bậc, và dùng $H^1$ để quyết định một lược đồ con có chuẩn tắc xạ ảnh hay không;
- dùng đối đồng điều để kiểm tra một bó khả nghịch có dồi dào hay không, và chuyển phép kiểm tra này sang các thành phần và sang các phủ hữu hạn;
- chứng minh một phát biểu cho mọi bó mạch lạc bằng phép tháo gỡ, và áp dụng phép này cho các ảnh trực tiếp qua các cấu xạ riêng;
- tính các đặc trưng Euler và các giống số học từ các dãy khớp;
- tìm chỉ số chính quy của một bó từ một bảng đối đồng điều, và từ đó đọc ra bậc của các phương trình.

## Kiến thức cần có

Từ Chương 1 bạn cần sự so sánh đối đồng điều đối với các môđun (@thm:shfc-compare), sự triệt tiêu ở các bậc lớn hơn số chiều (@thm:shfc-vanishing), đối đồng điều của một bó trên một tập con đóng (@eq:shfc-closed) và các bộ lọc của các bó (@lem:shfc-filtration). Bạn cũng cần các ảnh trực tiếp bậc cao (@prop:shfc-direct-image, @cor:shfc-leray).

Từ Chương 2 bạn cần các lược đồ afin (@thm:cech-affine), các phủ gồm ít tập afin (@cor:cech-bound, @thm:cech-compare) và các ảnh trực tiếp (@thm:cech-direct-image, @cor:cech-affine-morphism, @prop:cech-projection). Bạn cũng cần phép đổi cơ sở phẳng (@thm:cech-flat-base-change) và các tích (@thm:cech-kunneth).

Từ Chương 3 bạn cần đối đồng điều của $\mathcal{O}(m)$ (@thm:cpsp-cohomology, @cor:cpsp-numbers), các siêu mặt và các giao đầy đủ (@prop:cpsp-hypersurface, @thm:cpsp-intersection) và phức Koszul trên $\mathbb{P}^n$ (@lem:cpsp-koszul). Một lời giải dùng sự phân rã của các phân thớ trên $\mathbb{P}^1$ (@thm:cpsp-splitting).

Từ G13 bạn cần các bó mạch lạc trên các lược đồ xạ ảnh (@thm:qcoh-serre, @thm:qcoh-gamma-star, @prop:qcoh-extend-coherent), iđêan bão hòa (@thm:prj-saturation) và các phép nhúng Veronese (@prop:prj-veronese, @prop:prj-maps, @exr:lbd-segre). Bạn cũng cần các cấu xạ riêng (@prop:vlc-image, @prop:vlc-graph, @prop:vlc-finite-proper), bổ đề Chow (@exr:prj-chow) và các bó dồi dào (@def:lbd-ample, @lem:lbd-ample-rules, @thm:lbd-ample).

Từ A10 bạn cần bổ đề năm (@thm:chcx-five) và đặc trưng Euler của một phức (@prop:chcx-euler). Từ A7 bạn cần các miền nguyên đóng nguyên (@prop:intx-normal-local, @prop:intx-ufd-normal), và các iđêan nguyên tố liên kết cho một bài tập (@prop:pdec-ass-finite).
