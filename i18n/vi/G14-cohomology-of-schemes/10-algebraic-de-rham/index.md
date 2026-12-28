---
title: "Đối đồng điều de Rham đại số và dãy phổ từ Hodge đến de Rham"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/index.md
source_hash: "78d63b69"
translator: agent
reviewed_by: ""
---

Hãy đi một vòng quanh gốc tọa độ trong mặt phẳng phức và lấy tích phân của $\frac{dz}{z}$ dọc đường. Kết quả là $2\pi i$. Mọi lũy thừa khác của $z$, dương hay âm, đều cho $0$ (@fig:adrc-loop). Dạng $\frac{dz}{z}$ là một thương của các đa thức, nên đại số viết được nó trên mọi trường. Còn vòng thì thuộc về tôpô.

::: figure fig:adrc-loop {fig=g14-adrc-loop width=0.95}
Dạng $dz/z$ và một vòng quanh gốc tọa độ. Trái: vòng $z = e^{i\theta}$ trong mặt phẳng thủng. Phải: tích phân của $z^m\,dz$ từ $\theta = 0$ đến một điểm của vòng, với $m = -1$ và với $m = 1$. Với $m = -1$, đường đi trong mặt phẳng các giá trị không khép kín, và điểm cuối của nó là $2\pi i$. Với $m = 1$, nó khép kín.
:::

Trong chương này, ta tính đối đồng điều của một lược đồ trơn từ các dạng đại số của nó. Các bó $\Omega^p_X$ và vi phân $d$ tạo thành một phức. Đối đồng điều $H^n_{\mathrm{dR}}(X/k)$ của phức này xét cùng một lúc mọi bậc của dạng và mọi bậc của đối xích Čech. Nó tồn tại với mọi lược đồ trơn $X$ trên mọi trường $k$. Trên $\mathbb{C}$, nó là đối đồng điều của không gian các điểm phức.

Ta định nghĩa các nhóm này bằng phức Čech của Chương 2 và tính chúng cho các đường thẳng bỏ đi một số điểm, cho các không gian xạ ảnh và cho một đường cong eliptic. Sau đó một dãy phổ so sánh chúng với các nhóm $H^q(X, \Omega^p_X)$ của các Chương 3 đến 5. Với các đường cong và với các mặt trong $\mathbb{P}^3$, dãy phổ này cho ta số chiều chính xác.

Các phân thớ đường có các lớp ở bậc $2$, và tích của các lược đồ cho ta các tích tensor. Với các lược đồ xạ ảnh trơn liên thông hình học, ta chứng minh đối ngẫu Poincaré trên mọi trường. Ở cuối chương, ta phát biểu không kèm chứng minh các định lý so sánh của Serre và Grothendieck, và suy ra trường hợp xạ ảnh của định lý thứ hai từ định lý thứ nhất.

## Mục tiêu

Sau chương này bạn có thể:

- tính tay đối đồng điều de Rham của các đường cong afin bằng cách hạ cấp của cực điểm;
- viết các lớp trên một lược đồ xạ ảnh thành các đối xích Čech gồm các dạng, và nhân chúng với nhau;
- tìm các số Hodge của các mặt trong $\mathbb{P}^3$ và của các tích, và vẽ hình thoi Hodge;
- dùng dãy phổ từ Hodge đến de Rham, và quyết định trong các ví dụ xem nó có suy biến hay không;
- tính các lớp Chern thứ nhất từ các hàm chuyển của một phân thớ đường;
- chứng minh đối ngẫu Poincaré cho các lược đồ xạ ảnh trơn liên thông hình học trên một trường bất kỳ;
- nói các định lý so sánh khẳng định điều gì, và tính các chu kỳ trong hai ví dụ.

## Kiến thức cần có

Từ Chương 1 bạn cần các bó nhão (@lem:shfc-injective-flasque), cách mô tả các phân thớ đường bằng đối chu trình (@cor:shfc-picard) và @thm:shfc-compare. Từ Chương 2 bạn cần phức Čech của các phủ afin và sự so sánh nó với đối đồng điều của bó (@thm:cech-affine, @thm:cech-compare, @cor:cech-bound). Bạn cũng cần các phép làm mịn và các đối xích thay phiên (@lem:cech-carried, @prop:cech-alternating), tích cup (@prop:cech-cup), các mở rộng trường (@thm:cech-flat-base-change) và công thức Künneth (@thm:cech-kunneth).

Từ Chương 3 bạn cần đối đồng điều của $\mathbb{P}^n$ và của các siêu mặt (@thm:cpsp-cohomology, @thm:cpsp-bott, @lem:cpsp-sigma, @prop:cpsp-trace, @prop:cpsp-hypersurface, @thm:cpsp-intersection). Từ Chương 4 bạn cần tính hữu hạn và định lý triệt tiêu Serre (@thm:sfin-serre, @thm:sfin-proper, @cor:sfin-functions). Từ Chương 5 bạn cần đối ngẫu Serre (@thm:sdua-duality, @cor:sdua-smooth, @cor:sdua-connected, @cor:sdua-hodge-symmetry) và định lý về các thặng dư (@prop:sdua-repartitions, @thm:sdua-residues).

Từ G13 bạn cần bó vi phân (@prop:smo-affine-sheaf, @prop:smo-sheaf-rules, @prop:smo-locally-free, @prop:smo-jacobian, @thm:smo-regular, @thm:smo-euler, @cor:smo-hypersurface), giao của các tập mở afin (@prop:vlc-affine-intersection) và các hằng số trên lược đồ riêng (@prop:vlc-constants). Từ G7 bạn cần định lý Bertini (@thm:tspc-bertini).

Từ A10 bạn cần phức toàn phần và các dấu của nó (@def:chcx-total, @cor:chcx-rows-qis, @thm:chcx-five), hai định lý về phức kép và bộ lọc (@thm:dbcx-double, @thm:dbcx-convergence, @prop:dbcx-comparison, @prop:dbcx-resolution-each) và công thức Künneth trên một trường (@thm:exto-kunneth). Bạn cũng cần các hàm tử siêu dẫn xuất (@def:grss-hyperderived, @thm:grss-cartan-eilenberg), các bó nhão (@thm:drvf-flasque, @thm:grss-cech) và @lem:drvf-acyclic-complex.
