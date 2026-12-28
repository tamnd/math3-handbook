---
title: "Đa thức Hilbert"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/index.md
source_hash: "17b90482"
translator: agent
reviewed_by: ""
---

Hãy lấy một đường bậc ba xoắn trong không gian và ép nó vào một mặt phẳng (@fig:hpol-cubics). Với mỗi $a \neq 0$, đường cong $(s^3 : s^2t : ast^2 : t^3)$ là một đường bậc ba xoắn. Tại $a = 0$, các điểm của nó lập thành một đường bậc ba phẳng có một điểm lùi. Bây giờ ta đếm. Trên đường bậc ba xoắn, các thu hẹp của các dạng bậc $m$ lập thành một không gian có số chiều $3m + 1$, còn trên đường bậc ba phẳng, chúng lập thành một không gian có số chiều $3m$. Số đếm giảm đi một tại $a = 0$. Thế nhưng đối đồng điều nói rằng những con số thuộc loại này không thay đổi trong một họ tốt. Vậy số $1$ đã đi đâu?

::: figure fig:hpol-cubics {fig=g14-hpol-cubics width=0.95}
Các đường cong $(s^3 : s^2t : ast^2 : t^3)$ trong mảnh $t = 1$, ở đó chúng là $(s^3, s^2, as)$, với $a = 1$, $1/2$ và $1/5$, và giới hạn của chúng ứng với $a = 0$, nằm trong một mặt phẳng. Mũi tên tại điểm lùi chỉ phương mà giới hạn còn giữ lại; phương này đi ra khỏi mặt phẳng.
:::

Hàm $m \mapsto \chi(\mathcal{F}(m))$ là một đa thức với mỗi bó mạch lạc $\mathcal{F}$ trên một lược đồ xạ ảnh. Đa thức Hilbert này cho biết số chiều của giá, bậc và giống số học. Nó là như nhau đối với mọi thành viên của một họ phẳng. Trên một cơ sở nguyên, chiều ngược lại cũng đúng: nếu đa thức không đổi thì họ là phẳng. Vậy một đa thức duy nhất quyết định một giới hạn có phải là giới hạn đúng hay không, và nó tìm ra số $1$ còn thiếu.

Chương này cũng hỏi những đa thức như vậy còn dùng được đến đâu. Với nhiều phân thớ đường trên một lược đồ riêng, ta được một đa thức nhiều biến. Các hệ số ở bậc cao nhất của nó là các số giao, trong mọi số chiều và không cần giả thiết nào về tính trơn. Một iđêan và iđêan khởi đầu của nó có cùng một đa thức, nên mỗi đa thức Hilbert đều đến từ một tập hữu hạn các đơn thức.

Ở cuối chương, đa thức Hilbert cho ta các cận. Một đường cong nguyên bậc $d$ trong không gian xạ ảnh có giống số học nhiều nhất là $(d - 1)(d - 2)/2$. Mọi lược đồ con đóng có cùng một đa thức cho trước đều có một cận chung cho bậc của các phương trình của chúng. Đây là bước đầu tiên trên con đường đi đến một không gian mà các điểm là các lược đồ con này.

## Mục tiêu

Sau chương này bạn có thể:

- tính đa thức Hilbert của một đường cong hoặc của một lược đồ hữu hạn, và đọc ra bậc và giống số học của nó;
- nói từ bậc nào trở đi hàm Hilbert bằng đa thức này, và hiệu của chúng đo điều gì;
- tính các số giao của các phân thớ đường trên một lược đồ riêng từ các đặc trưng Euler;
- dùng đa thức Hilbert để quyết định một họ trên một cơ sở nguyên có phẳng hay không, và chứng minh rằng một danh sách phương trình xác định một giới hạn phẳng;
- làm suy biến một lược đồ xạ ảnh thành một lược đồ cho bởi các đơn thức;
- tìm một cận cho giống của một đường cong theo bậc của nó, và một cận cho chỉ số chính quy của một bó iđêan theo đa thức Hilbert của nó.

## Kiến thức cần có

Từ A7 bạn cần các iđêan nguyên tố liên kết (@prop:pdec-ass-finite), đa thức Hilbert của một môđun phân bậc (@thm:hsam-hilbert), số chiều sau khi chia theo một phần tử (@prop:hsam-hypersurface), các môđun phẳng trên một vành địa phương (@thm:flt-local-free) và các cơ sở Gröbner (@prop:grob-exists, @prop:grob-macaulay). Mục 9.4 chứng minh phát biểu @thm:flt-hilbert-polynomial. Định nghĩa cho các đa tạp xạ ảnh trong G7 là @def:bzt-hilbert-polynomial.

Từ G13 bạn cần số chiều của các lược đồ trên một trường (@prop:mph-dimension), sự thác triển các lát cắt (@lem:qcoh-extend), các phân thớ đường dồi dào (@thm:lbd-ample, @prop:prj-quasi-proper), các điểm trơn (@prop:smo-fields, @thm:smo-regular) và các giới hạn phẳng (@thm:flm-limit). Hai ví dụ ở đó gần với các ví dụ của ta (@ex:flm-cubic, @ex:flm-lines).

Từ các Chương 1 đến 3 bạn cần các ảnh trực tiếp (@cor:shfc-leray, @prop:cech-projection), phép đổi cơ sở và các tích (@thm:cech-flat-base-change, @thm:cech-kunneth) và các số của $\mathcal{O}(m)$ (@eq:cpsp-euler, @cor:cpsp-numbers, @thm:cpsp-projective-bundle).

Từ Chương 4 bạn cần các định lý của Serre (@thm:sfin-serre, @thm:sfin-gamma-star), tính hữu hạn (@thm:sfin-proper), đặc trưng Euler (@lem:sfin-devissage, @prop:sfin-euler), chỉ số chính quy (@thm:sfin-mumford, @cor:sfin-equations) và ba phép tính (@ex:sfin-plane-curves, @ex:sfin-double-line, @ex:sfin-regularities).

Từ Chương 6 bạn cần bậc trên các đường cong (@def:rrcv-degree, @thm:rrcv-degree, @prop:rrcv-pullback) và, trong một lời giải, @lem:rrcv-finite. Chương 8 cho ta tính không đổi của đa thức trong một họ phẳng (@cor:cohb-hilbert). Ta so sánh với các số giao trên một mặt trong Chương 7 (@def:rrsf-intersection, @prop:rrsf-ruled, @thm:rrsf-nakai-moishezon). Chỉ có phần so sánh trong Mục 9.3 dùng đến chúng.
