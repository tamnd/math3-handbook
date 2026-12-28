---
title: "Đối đồng điều và phép đổi cơ sở, tính nửa liên tục"
source: content/G14-cohomology-of-schemes/08-base-change/index.md
source_hash: "facc82f6"
translator: agent
reviewed_by: ""
---

Hai đường thẳng trong $\mathbb{P}^3$ không gặp nhau có hai hàm toàn cục độc lập: hàm bằng $1$ trên đường này và bằng $0$ trên đường kia, hoặc ngược lại. Bây giờ hãy di chuyển một đường cho đến khi nó gặp đường kia (@fig:cohb-skew). Hai đường thẳng có một điểm chung lập thành một đường cong liên thông, và trên đường cong đó chỉ có các hằng số là hàm toàn cục. Hàm thứ hai đã đi đâu?

::: figure fig:cohb-skew {fig=g14-cohb-skew width=0.95}
Hai đường thẳng chéo nhau tiến lại gần nhau khi một tham số $t$ đi từ $1$ đến $0$. Tại $t = 0$ chúng cắt nhau, và giới hạn có một điểm nhúng với một vectơ tiếp xúc hướng ra ngoài mặt phẳng. Lược đồ ở phía dưới gồm hai đường thẳng nằm trên trục $t$, cắt nhau phía trên $t = 0$. Lược đồ này có một điểm ứng với mỗi thành phần liên thông của một thớ.
:::

Nếu họ này là phẳng thì hàm ấy không mất đi. Giới hạn có một hàm lũy linh tại điểm chung, và hàm này nhớ hai đường thẳng đã tiến lại gần nhau theo hướng nào. Với các họ phẳng, có một định lý giải thích điều này: hiệu $h^0(\mathcal{O}) - h^1(\mathcal{O})$ là như nhau với mọi thành viên của họ, và tại một thành viên đặc biệt, $h^0$ chỉ có thể lớn hơn.

Trong chương này, một lược đồ hoặc một bó thay đổi theo một tham số $y \in Y$. Các thành viên là các thớ của một cấu xạ riêng $f : X \to Y$. Ta so sánh đối đồng điều của một thớ riêng lẻ với các bó $R^if_\ast\mathcal{F}$, là các bó thuộc về cả họ. Công cụ chính là một phức hữu hạn gồm các môđun xạ ảnh trên vành của cơ sở. Phức này tính đối đồng điều của mọi thớ cùng một lúc, và biến mỗi câu hỏi thành một câu hỏi về hạng của các ma trận.

Nửa sau của chương gồm các ứng dụng. Các phân thớ đường trong một họ mà tầm thường trên mỗi thớ đều đến từ cơ sở. Các nhóm $H^1(X, \mathcal{O}_X)$, $H^1(X, \mathcal{T}_X)$ và $H^0(Z, \mathcal{N}_{Z/X})$ đếm các phương mà theo đó lần lượt một phân thớ đường, một lược đồ trơn và một lược đồ con đóng có thể thay đổi. Ở cuối chương, ta xét một thớ cùng với mọi lân cận vô cùng bé của nó. Cách làm này cho ta tính liên thông của các thớ, cấu trúc của các cấu xạ riêng có các thớ hữu hạn, và định lý chính Zariski.

## Mục tiêu

Sau chương này bạn có thể:

- thay phức Čech của một họ phẳng bằng một phức hữu hạn gồm các môđun xạ ảnh, và tính đối đồng điều của mọi thớ từ phức đó;
- xác định $h^i$ nhảy ở đâu, và chứng minh rằng các ảnh trực tiếp là tự do địa phương nếu không có bước nhảy;
- kiểm tra tại một điểm của cơ sở xem $R^if_\ast\mathcal{F}$ có giao hoán với phép đổi cơ sở hay không;
- tìm các phân thớ đường trên $\mathbb{P}(\mathcal{E})$ và trên các tích với $\mathbb{P}^n$;
- tính các biến dạng cấp một của các phân thớ đường, của các lược đồ trơn và của các lược đồ con đóng;
- dùng định lý về hàm hình thức, chứng minh rằng các thớ là liên thông, và phân tích một cấu xạ riêng qua một cấu xạ hữu hạn.

## Kiến thức cần có

Từ Chương 1 bạn cần các mở rộng xem như các lớp trong $H^1$ (@prop:shfc-ext-one), các phân thớ đường xem như các lớp trong $H^1$ (@cor:shfc-picard), các giới hạn trực tiếp (@thm:shfc-colimit) và sự triệt tiêu ở các bậc lớn hơn số chiều (@thm:shfc-vanishing). Từ Chương 2 bạn cần các lược đồ afin và phức Čech (@thm:cech-affine, @cor:cech-reduced, @cor:cech-affine-morphism, @thm:cech-compare). Bạn cũng cần các ảnh trực tiếp (@thm:cech-direct-image, @prop:cech-projection), phép đổi cơ sở (@eq:cech-base-change, @thm:cech-flat-base-change) và các phủ kép của @ex:cech-double-cover. Một lời giải dùng @thm:cech-kunneth.

Từ Chương 3 bạn cần đối đồng điều của $\mathcal{O}(m)$ trên $\mathbb{P}^n$ và trên các phân thớ xạ ảnh (@thm:cpsp-cohomology, @thm:cpsp-projective-bundle), các siêu mặt và các giao đầy đủ (@prop:cpsp-hypersurface, @thm:cpsp-intersection) và các phân thớ trên đường thẳng (@thm:cpsp-splitting). Từ Chương 4 bạn cần các định lý của Serre (@thm:sfin-serre, @thm:sfin-gamma-star) và tính hữu hạn của các ảnh trực tiếp (@thm:sfin-proper, @cor:sfin-functions). Ba nhận xét nhắc đến các Chương 5 và 6 (@cor:sdua-smooth, @lem:sdua-conormal, @thm:rrcv-riemann-roch). Không có chứng minh nào dùng các kết quả này.

Từ G13 bạn cần các cấu xạ phẳng (@def:flm-flat, @prop:flm-affine, @lem:flm-slicing, @thm:flm-smooth) với hai ví dụ (@ex:flm-lines, @ex:flm-cubic). Phát biểu @thm:flm-hilbert được chứng minh trong chương này. Về các bó tựa mạch lạc bạn cần @prop:qcoh-tilde-rules, @thm:qcoh-affine, @prop:qcoh-nakayama, @thm:qcoh-constant-rank và @thm:qcoh-relative-spec. Về các vi phân bạn cần @prop:smo-sheaf-rules, @prop:smo-locally-free, @thm:smo-euler, @thm:smo-lifting, @lem:smo-lifts, @cor:smo-hypersurface, @thm:smo-regular và @thm:smo-adjunction. Về các cấu xạ riêng và các cấu xạ hữu hạn bạn cần @prop:vlc-affine-intersection, @prop:vlc-constants, @prop:vlc-proper-rules, @prop:mph-finite-closed, @prop:mph-closed-points, @prop:fpr-image và @def:fpr-geometrically. Bạn cũng cần phép nổ tại một điểm (@prop:prj-blow-up-pieces), các phân thớ đường trên $\mathbb{P}^n$ (@cor:lbd-pic-pn) và hai hàm tử (@def:fop-tangent, @def:fop-hilbert). Ta so sánh với @thm:mph-zariski và @thm:vlc-nagata.

Từ A6 và A7 bạn cần bổ đề Nakayama (@thm:jrad-nakayama), các môđun xạ ảnh (@prop:flt-projective), các vành địa phương chính quy (@thm:rlr-domain) và các đầy đủ hóa (@prop:acmp-rees-noetherian, @lem:acmp-stable-finite, @prop:acmp-same-topology, @lem:acmp-compare, @prop:acmp-local, @cor:acmp-embeds). Từ A10 bạn cần nón của một cấu xạ (@def:lexh-cone, @cor:lexh-cone-qis), bổ đề năm (@thm:chcx-five) và tính phẳng qua $\operatorname{Tor}$ (@thm:exto-flat). Ví dụ về một đường bậc ba dùng một kết quả về đường cong của G7 (@cor:cdiv-one-pole).
