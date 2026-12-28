---
title: "Đối ngẫu Serre"
source: content/G14-cohomology-of-schemes/05-serre-duality/index.md
source_hash: "3bfd9156"
translator: agent
reviewed_by: ""
---

Cho $k$ là một trường, và cho $C$ là một đường cong phẳng bậc $4$ trên $k$. Với mỗi số nguyên $m$, ta tính số chiều của $H^0(C, \mathcal{O}_C(m))$ và của $H^1(C, \mathcal{O}_C(m))$. Ta viết các số này thành hai hàng (@fig:sdua-quartic). Hàng thứ hai chính là hàng thứ nhất đọc từ phải sang trái. Vì sao?

::: figure fig:sdua-quartic {fig=g14-sdua-quartic width=0.95}
Các số $h^0(\mathcal{O}_C(m))$ và $h^1(\mathcal{O}_C(m))$ của một đường cong phẳng bậc $4$. Phép quay nửa vòng quanh tâm, nằm giữa $m = 0$ và $m = 1$, đổi chỗ hai hàng cho nhau.
:::

Nếu $C$ trơn thì bó chính tắc của nó là $\mathcal{O}_C(1)$. Vậy hình vẽ cho thấy rằng $H^1(\mathcal{O}_C(m))$ có cùng số chiều với $H^0(\omega_C \otimes \mathcal{O}_C(-m))$. Đây không phải là một sự trùng hợp ngẫu nhiên của các số chiều. Hai không gian này đối ngẫu với nhau, qua một phép ghép cặp mà bước cuối là một ánh xạ $H^1(C, \omega_C) \to k$ duy nhất, gọi là vết. Hơn nữa, đường cong $C$ không nhất thiết phải trơn. Với bốn đường thẳng, hoặc với một đường thẳng được tính bốn lần, các số vẫn như vậy, mặc dù ở đó không có bó chính tắc nào của các vi phân.

Trong chương này ta tìm xem cái gì thay thế cho bó chính tắc. Với một lược đồ xạ ảnh $X$ có số chiều $n$, ta tìm một bó mạch lạc $\omega^\circ_X$ sao cho với mỗi bó mạch lạc $\mathcal{F}$, không gian $H^n(X, \mathcal{F})$ đối ngẫu với $\operatorname{Hom}(\mathcal{F}, \omega^\circ_X)$. Một bó như vậy luôn tồn tại. Nó chi phối bậc cao nhất. Ở các bậc thấp hơn, tính đối ngẫu có thể không còn đúng. Tính đối ngẫu đúng ở mọi bậc khi và chỉ khi mọi thành phần của $X$ đều có số chiều $n$ và các vành địa phương của $X$ thỏa mãn một điều kiện đại số, đó là điều kiện của Cohen và Macaulay.

Trước hết ta xây dựng công cụ mà các bậc thấp hơn cần đến, đó là các nhóm $\operatorname{Ext}^i(\mathcal{F}, \mathcal{G})$ và các bó $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$. Sau đó ta chứng minh tính đối ngẫu cho $\mathbb{P}^n$, rồi chuyển nó sang một lược đồ con đóng $X \subseteq \mathbb{P}^N$. Tiếp theo ta tính $\omega^\circ_X$: với các lược đồ trơn, đó là bó chính tắc, còn với các giao đầy đủ, đó là một phép xoắn của $\mathcal{O}_X$. Với các đường cong, ta tìm lại được ánh xạ vết dưới dạng một tổng các thặng dư.

## Mục tiêu

Sau chương này bạn có thể:

- tính các nhóm $\operatorname{Ext}$ của các bó mạch lạc từ các môđun $\operatorname{Ext}$ địa phương và từ các giải thức;
- phát biểu và chứng minh tính đối ngẫu trên $\mathbb{P}^n_k$ cho mọi bó mạch lạc;
- xây dựng bó đối ngẫu hóa của một lược đồ xạ ảnh từ một phép nhúng, và chứng minh rằng bó này không phụ thuộc vào phép nhúng;
- dùng các dãy chính quy hoặc dùng $\operatorname{Ext}$ để quyết định một vành có là Cohen-Macaulay hay không;
- chứng minh rằng tính đối ngẫu đúng ở mọi bậc khi và chỉ khi $X$ là Cohen-Macaulay với mọi thành phần có cùng số chiều, và suy ra rằng các ước dồi dào là liên thông;
- tìm bó đối ngẫu hóa của một giao đầy đủ, của một lược đồ trơn và của một đường cong kỳ dị;
- chứng minh định lý thặng dư cho các đường cong trong mọi đặc số, và dùng định lý này để mô tả $H^1$ bằng các phần chính.

## Kiến thức cần có

Từ Chương 1 bạn cần biết rằng có đủ các bó môđun nội xạ (@thm:shfc-injectives), cần phép thác triển bởi 0 (@prop:shfc-extension-zero, @eq:shfc-open-closed) và các mở rộng của các bó (@prop:shfc-ext-one). Bạn cũng cần đối đồng điều của một bó trên một tập con đóng (@eq:shfc-closed) và sự triệt tiêu ở các bậc lớn hơn số chiều (@thm:shfc-vanishing).

Từ Chương 2 bạn cần các lược đồ afin (@thm:cech-affine), các phủ gồm ít tập afin (@cor:cech-bound), các cấu xạ afin (@cor:cech-affine-morphism) và các tích (@thm:cech-kunneth). Một lời giải dùng công thức chiếu (@prop:cech-projection).

Từ Chương 3 bạn cần đối đồng điều của $\mathcal{O}(m)$ (@thm:cpsp-cohomology), vết và phép ghép cặp trên $\mathbb{P}^n$ (@prop:cpsp-trace, @thm:cpsp-pairing, @cor:cpsp-duality) và các số Hodge của $\mathbb{P}^n$ (@thm:cpsp-bott). Một ví dụ trở lại với đường bậc ba xoắn (@ex:cpsp-twisted-cubic). Các lời giải còn dùng các số của $\mathbb{P}^n$ (@cor:cpsp-numbers), các giao đầy đủ (@prop:cpsp-hypersurface, @thm:cpsp-intersection) và sự phân rã của các phân thớ trên $\mathbb{P}^1$ (@thm:cpsp-splitting).

Từ Chương 4 bạn cần các định lý của Serre (@thm:sfin-serre) và các hàm toàn cục (@cor:sfin-functions). Các lời giải còn dùng @prop:sfin-ample-finite, @eq:sfin-gap và đường cong $C_4$ của Mục 4.1.

Từ G13 bạn cần các bó mạch lạc trên các lược đồ afin và trên các lược đồ xạ ảnh (@prop:qcoh-tilde-rules, @thm:qcoh-serre, @cor:qcoh-graded-presentation) và các điểm đóng (@prop:mph-closed-points). Bạn cũng cần các bó dồi dào (@thm:lbd-ample) và các điểm liên kết (@lem:lbd-associated). Về các vi phân bạn cần @prop:smo-sheaf-rules, @prop:smo-locally-free, @thm:smo-regular, @lem:smo-det, @cor:smo-hypersurface và @prop:smo-fields, còn trong các lời giải thì cần @prop:smo-permanence và @exr:smo-products. Các đường cong còn cần @thm:vlc-proper, @thm:vlc-extend và @prop:vlc-image, và các lược đồ liên thông cần @prop:lrs-idempotents.

Từ A10 bạn cần các hàm tử dẫn xuất (@thm:drvf-universal, @thm:drvf-flasque, @prop:drvf-closed), các giải thức (@thm:resl-comparison, @thm:resl-horseshoe) và $\operatorname{Ext}$ của các môđun (@def:exto-ext, @thm:exto-ext-balance, @thm:exto-extensions). Bạn cũng cần phức Koszul (@eq:exto-koszul-d, @thm:exto-koszul-regular), dãy phổ Grothendieck (@thm:grss-grothendieck) và bổ đề năm (@thm:chcx-five).

Từ A7 bạn cần các iđêan nguyên tố liên kết (@prop:pdec-ass-nonempty, @prop:pdec-ass-finite, @thm:pdec-zero-divisors), tính chất tránh nguyên tố (@prop:kpit-avoidance) và số chiều (@prop:nlst-catenary, @prop:hsam-hypersurface, @prop:hsam-parameters-exist). Bạn cũng cần các vành địa phương chính quy (@thm:rlr-domain, @prop:rlr-quotient, @prop:rlr-polynomial, @prop:rlr-polynomial-local) và, đối với các đường cong, cần các đầy đủ hóa (@prop:acmp-tensor) và bao đóng nguyên (@prop:dede-closure). Từ A6 bạn cần bổ đề Nakayama (@thm:jrad-nakayama) và các định thức (@prop:talg-det-top).

Mục 5.8 so sánh các kết quả ở đó với các phân bố, các thặng dư và định lý Riemann-Roch trong G7 (@def:cdiv-repartition, @prop:cdiv-residues, @thm:cdiv-riemann-roch). Bạn có thể đọc mục này mà không cần đến chúng.
