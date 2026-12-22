---
title: Họ chuẩn tắc và định lý ánh xạ Riemann
source: content/N5-complex-analysis/10-riemann-mapping/index.md
source_hash: "6668b252"
translator: agent
reviewed_by: ""
---

Cắt đĩa đơn vị dọc theo bán kính từ $-1$ tới $0$. Đĩa có vết cắt còn lại trông không giống đĩa: nó có một đoạn biên mà nó chạm tới từ hai phía. Dù vậy, vẫn có một ánh xạ chỉnh hình song ánh từ đĩa có vết cắt lên đĩa, được dựng từ một căn bậc hai và vài ánh xạ Möbius. @fig:rmt-opening cho thấy ánh xạ này biến đổi một lưới tọa độ cực như thế nào. Định lý ánh xạ Riemann nói rằng điều tương tự đúng cho mọi miền đơn liên khác $\mathbb{C}$. Miền đó có thể có biên gồ ghề như một fractal, và vẫn có một ánh xạ bảo giác đưa nó lên đĩa.

::: figure fig:rmt-opening {fig=n5-rmt-opening width=1}
(a) Đĩa có vết cắt $U = \mathbb{D} \setminus (-1, 0]$ và nghịch ảnh của các đường tròn $|w| = 0.25, 0.5, 0.75, 0.9$ và của mười sáu bán kính qua ánh xạ Riemann $f$ của $U$ với $f(1/2) = 0$ và $f'(1/2) > 0$. (b) Đĩa cùng các đường tròn và các bán kính.
:::

Không có công thức nào cho ánh xạ trong trường hợp tổng quát, nên chứng minh phải tìm nó theo cách khác. Nó tìm ánh xạ có đạo hàm lớn nhất tại một điểm trong số các ánh xạ đơn ánh vào đĩa. Giá trị lớn nhất tồn tại nhờ một định lý compact cho các hàm chỉnh hình, định lý Montel về họ chuẩn tắc, xuất phát từ định lý Arzelà-Ascoli của N3. Chương này trước hết xây dựng không gian các hàm chỉnh hình với sự hội tụ đều địa phương, rồi chứng minh định lý Montel và định lý ánh xạ. Chương kết thúc với những gì xảy ra tại biên, hàm Koebe, và một phép lặp của Koebe để tính ánh xạ.

## Mục tiêu

Sau chương này bạn có thể:

- dùng mêtric của sự hội tụ đều địa phương trên các hàm chỉnh hình của một tập mở, và tính đầy đủ của nó;
- quyết định một họ hàm chỉnh hình có bị chặn địa phương hay chuẩn tắc không, và áp dụng định lý Montel;
- phát biểu và chứng minh định lý ánh xạ Riemann và tính duy nhất của ánh xạ chuẩn hóa;
- chứng minh rằng các điều kiện thông thường để một miền là đơn liên là tương đương;
- tìm ánh xạ Riemann của các nửa mặt phẳng, các dải, các hình quạt và các miền có vết cắt, và dùng hàm Koebe;
- tính một ánh xạ Riemann bằng phép lặp Koebe, với các cận cho đạo hàm tại điểm gốc.

## Kiến thức cần có

Từ Chương 9 bạn cần ánh xạ bảo giác, các ánh xạ $\varphi_a$, bổ đề Schwarz và các tự đẳng cấu của đĩa (@def:conf-equivalent, @prop:conf-phi, @thm:conf-schwarz-lemma, @thm:conf-disc-automorphisms). Từ Chương 7 bạn cần định lý Hurwitz và các hệ quả của nó cho hàm đơn ánh (@thm:argp-hurwitz, @cor:argp-univalent-limits, @prop:argp-univalent-derivative). Từ Chương 4 bạn cần sự hội tụ đều địa phương, định lý Weierstrass về giới hạn, các ước lượng Cauchy, dạng tổng quát của định lý Cauchy và nguyên lý môđun cực đại (@def:cif-locally-uniform, @thm:cif-weierstrass, @thm:cif-estimates, @thm:cif-general-formula, @thm:cif-maximum-modulus). Từ Chương 3 bạn cần các miền đơn liên, căn trên chúng và nguyên hàm (@def:cint-simply-connected, @cor:cint-log-simply-connected, @thm:cint-primitive-exists). Từ N3 bạn cần không gian mêtric đầy đủ và định lý Arzelà-Ascoli (@def:cmpl-complete, @thm:asc-arzela-ascoli, @prop:asc-diagonal).
