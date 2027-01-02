---
title: "Chiều phủ"
source: content/G27-dimension-and-continua/04-covering-dimension/index.md
source_hash: "197e2a33"
translator: agent
reviewed_by: ""
---

Một bức tường gạch phủ mặt phẳng, và không có điểm nào của bức tường nằm trong quá ba viên gạch. Năm 1911, Lebesgue nhận thấy rằng con số này không phụ thuộc vào kích thước của các viên gạch. Ta không thể phủ một hình vuông bởi các tập đóng nhỏ sao cho mỗi điểm nằm trong không quá hai tập trong số đó.

::: figure fig:covd-opening {fig=g27-covd-opening width=0.95}
(a) Một bức tường gạch. Mỗi hàng lệch nửa viên gạch, nên tại một điểm có không quá ba viên gạch gặp nhau, và tại mỗi góc được đánh dấu có đúng ba viên gặp nhau. (b) Một lưới các hình vuông. Tại mỗi góc được đánh dấu có bốn hình vuông gặp nhau.
:::

Chương này biến con số ấy thành một chiều cho các không gian chuẩn tắc, đó là chiều phủ $\dim X$. Sau đó chương đưa ra những cách khác để tính nó: bằng các vách ngăn, bằng các ánh xạ vào mặt cầu, bằng mọi phủ mở của một không gian paracompact và bằng các ánh xạ vào đa diện.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính cấp của một phủ, và chứng minh rằng tập Cantor có chiều $0$ và $[0, 1]$ có chiều $1$;
- chứng minh rằng chiều không tăng khi chuyển sang không gian con đóng, rằng một hợp đếm được của các tập đóng có chiều không quá $n$ thì có chiều không quá $n$, và rằng $\dim \beta X = \dim X$;
- kiểm tra chiều của một không gian chuẩn tắc bằng các vách ngăn giữa các tập đóng và bằng việc mở rộng các ánh xạ vào mặt cầu;
- chứng minh định lý Dowker: trong một không gian Hausdorff paracompact có chiều không quá $n$, mỗi phủ mở có một phủ mịn hơn mở có cấp không quá $n$;
- chứng minh rằng một compactum có chiều không quá $n$ khi và chỉ khi nó có các ε-ánh xạ vào các đa diện có chiều không quá $n$, và chặn chiều của một tích các không gian compact;
- tính cấp và thần kinh của các phủ lưới và các phủ gạch bằng gói Go `covers`.

## Kiến thức cần có

Từ G1, bạn cần [[normal-space|không gian chuẩn tắc]] (@def:sax-normal, @prop:sax-regular-nbhd), bổ đề co phủ (@lem:ury-shrinking) và bổ đề Urysohn (@thm:ury-urysohn). Bạn cũng cần định lý mở rộng Tietze (@thm:ury-tietze) và các [[partition-of-unity|phân hoạch đơn vị]] hữu hạn (@thm:ury-partition). Các công cụ khác từ G1 là [[paracompact-space|không gian paracompact]] và phủ mịn hơn (@def:metz-paracompact, @def:metz-refinement, @thm:metz-paracompact-normal), cùng [[top-connected-space|không gian liên thông]] (@def:tcon-connected). Bạn cũng cần tích của các không gian compact (@thm:tcpt-finite-product) và [[sorgenfrey-line|đường thẳng Sorgenfrey]] (@prop:sax-sorgenfrey). Từ N3, bạn cần số Lebesgue (@thm:cpt-lebesgue-number) và [[cantor-set|tập Cantor]] (@def:cpt-cantor-set, @prop:cpt-cantor-digits). Từ G5, bạn cần [[simplicial-complex|phức đơn hình]] (@def:shom-simplicial-complex). Từ Chương 2, bạn cần phủ co của một phủ (@def:pcpt-shrinking, @prop:pcpt-shrinking), cùng thần kinh và các ánh xạ chính tắc của nó (@def:pcpt-nerve, @def:pcpt-space, @def:pcpt-canonical, @thm:pcpt-nerve-map). Từ Chương 3, bạn cần bao đóng trong $\beta X$ (@thm:stch-c-star).
