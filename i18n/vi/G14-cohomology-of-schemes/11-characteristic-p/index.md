---
title: "Đặc số p và sự suy biến của dãy phổ"
source: content/G14-cohomology-of-schemes/11-characteristic-p/index.md
source_hash: "1c033539"
translator: agent
reviewed_by: ""
---

Hãy nhìn hàng $1, 5, 10, 10, 5, 1$ của tam giác Pascal (@fig:dgen-pascal). Các số bên trong của nó chia hết cho $5$. Vậy $(x + y)^5 = x^5 + y^5$ modulo $5$: lũy thừa bậc năm bảo toàn các tổng. Bây giờ hãy chia các số bên trong cho $5$. Các thương $1, 2, 2, 1$ không để lại dấu vết nào trong số học modulo $5$, nhưng ta thấy chúng trong số học modulo $25$. Với mỗi số nguyên tố $p$, hàng $p$ có cả hai tính chất.

::: figure fig:dgen-pascal {fig=g14-dgen-pascal width=0.95}
Các hàng từ $0$ đến $5$ của tam giác Pascal. Bốn số bên trong của hàng $5$ là các bội của $5$ nằm trong khung. Các mũi tên dẫn đến thương của chúng khi chia cho $5$.
:::

Chương này dùng cả hai tính chất đó cho các lược đồ. Theo tính chất thứ nhất, lũy thừa bậc $p$ của các hàm là một cấu xạ $F$ từ một lược đồ $X$ trên một trường có đặc số $p$ đến một lược đồ thứ hai $X'$. Định lý Cartier nói rằng các bó đối đồng điều của phức các dạng trên $X$ là các bó dạng trên $X'$. Các thương trong tính chất thứ hai là các hệ số của một đa thức $P$. Đa thức này cho ta phép cộng trong một vành $W_2(k)$ gồm các số modulo $p^2$, và cùng với nó là một phép chia cho $p$.

Định lý chính là của Deligne và Illusie. Nếu $X$ trơn có số chiều nhỏ hơn $p$ trên một trường hoàn chỉnh, và có một phiên bản modulo $p^2$, thì phức các dạng là một tổng trực tiếp của các bó đối đồng điều của nó. Với $X$ riêng, từ đó suy ra rằng dãy phổ từ Hodge đến de Rham suy biến. Một lược đồ riêng trơn trong đặc số $0$ có các phép rút gọn với cùng các số Hodge, nên dãy phổ của nó cũng suy biến. Cũng phương pháp này chứng minh định lý triệt tiêu của Kodaira, Akizuki và Nakano.

## Mục tiêu

Sau chương này bạn có thể:

- tính các ánh xạ $C^{-1}$ và $C$ của định lý Cartier trên đường thẳng và trên không gian afin;
- tìm hệ số Hasse của một đường cong bậc ba, và cùng với nó là số điểm modulo $p$;
- tính toán với các vectơ Witt cắt cụt độ dài hai, và nâng các lược đồ cùng các cấu xạ Frobenius modulo $p^2$;
- chứng minh định lý Deligne và Illusie khi số chiều nhỏ hơn $p$;
- chuyển một phát biểu từ đặc số $p$ sang đặc số $0$ bằng một mô hình trên một vành kiểu hữu hạn trên $\mathbb{Z}$;
- dùng định lý triệt tiêu của Kodaira, Akizuki và Nakano, và chứng minh nó;
- nói giả thiết nào không được thỏa mãn trong các phản ví dụ đã biết trong đặc số $p$.

## Kiến thức cần có

Từ Chương 10 bạn cần phức de Rham và phức Čech toàn phần của nó (@lem:adrc-differential, @prop:adrc-cech), tích của các đối xích cùng các dấu của nó (@eq:adrc-total, @eq:adrc-product, @eq:adrc-leibniz), và dãy phổ (@thm:adrc-spectral, @prop:adrc-curves, @ex:adrc-surfaces).

Từ Chương 1 bạn cần @thm:shfc-vanishing. Từ Chương 2 bạn cần sự so sánh với đối đồng điều Čech (@thm:cech-affine, @thm:cech-compare), phức Čech các bó (@lem:cech-resolution), các lược đồ afin có các hàm lũy linh (@cor:cech-reduced) và công thức chiếu (@prop:cech-projection). Bạn cũng cần các mở rộng trường (@thm:cech-flat-base-change), công thức Künneth (@thm:cech-kunneth) và @ex:cech-double-cover. Từ các Chương 3 đến 5 bạn cần công thức Bott (@thm:cpsp-bott), tính hữu hạn (@thm:sfin-proper), các bó dồi dào (@thm:sfin-ample, @prop:sfin-ample-finite) và đối ngẫu Serre (@cor:sdua-smooth).

Từ Chương 8 bạn cần phép thay một phức phẳng (@lem:cohb-perfect), và trong một bài tập, bạn cần @lem:cohb-affine-deformation. Các ví dụ và bài tập dùng các kết quả về đường cong và mặt của các Chương 6 và 7 (@prop:rrcv-ample, @cor:rrcv-vanishing, @ex:rrsf-points, @thm:rrsf-weil-bound).

Từ G13 bạn cần các cấu xạ trơn và étale (@def:smo-smooth, @prop:smo-unramified, @prop:smo-permanence, @prop:smo-sheaf-rules, @thm:smo-regular). Công cụ quan trọng nhất là phép nâng các đồng cấu (@lem:smo-lifts, @thm:smo-lifting, @thm:smo-etale-local). Bạn cũng cần các cấu xạ phẳng (@thm:flm-smooth, @cor:flm-smooth-locus, @thm:flm-generic-freeness), các cấu xạ kiểu hữu hạn (@cor:mph-generic-image, @prop:mph-closed-points, @prop:mph-spreading, @exr:mph-ax, @exr:fpr-surjective), các lược đồ tách (@prop:vlc-cover), bổ đề Chow (@exr:prj-chow) và các bó dồi dào (@lem:lbd-ample-rules, @thm:lbd-ample).

Từ A5 bạn cần các trường hoàn chỉnh (@def:sepn-perfect). Từ A7 bạn cần các môđun phẳng (@prop:flt-dedekind, @thm:flt-local-free) và các vành địa phương chính quy (@thm:rlr-domain). Từ A10 bạn cần công thức Künneth trên một trường (@thm:exto-kunneth), các phức kép (@thm:dbcx-double, @prop:dbcx-resolution-each) và phạm trù dẫn xuất (@prop:dcat-roofs).
