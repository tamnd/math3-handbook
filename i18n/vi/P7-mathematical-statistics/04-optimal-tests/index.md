---
title: "Kiểm định: bổ đề Neyman-Pearson và kiểm định mạnh nhất đều"
source: content/P7-mathematical-statistics/04-optimal-tests/index.md
source_hash: "4073e177"
translator: agent
reviewed_by: ""
---

Hai máy có $10$ và $22$ lần hỏng trong cùng một khoảng thời gian. Cách so sánh thông thường coi tổng $32$ là cố định và tưởng tượng rằng ta tung một đồng xu cân đối $32$ lần (@fig:umpt-two-machines). Chương này chứng minh rằng kiểm định đó, có rút thăm tại ngưỡng, là kiểm định tốt nhất trong một lớp rộng.

::: figure fig:umpt-two-machines {fig=p7-umpt-two-machines width=0.8}
Phân phối của số lần hỏng của máy thứ nhất khi biết có tất cả $32$ lần hỏng, nếu hai máy tốt như nhau. Các cột tô đặc ứng với các giá trị không vượt quá $10$. Tổng của chúng là $0.0251$. Các cột tô nhạt ở bên phải ứng với các giá trị ít nhất bằng $22$.
:::

Hiếm khi có một kiểm định tốt hơn mọi kiểm định khác tại mỗi giả thuyết đối. Vì vậy ta tìm kiểm định tốt nhất dưới một điều kiện: kiểm định phải không chệch, hoặc phải tôn trọng một tính đối xứng. Ở cuối chương, ta hỏi một kiểm định có thể tốt đến mức nào, và sai lầm của nó giảm nhanh ra sao khi dữ liệu tăng lên.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm một kiểm định tốt nhất dưới nhiều điều kiện bằng bổ đề Neyman-Pearson suy rộng;
- kiểm định xem một tham số có thuộc một khoảng nhỏ hay không, và tính lực;
- tính một kiểm định hai phía không chệch, kể cả cho các số đếm;
- loại bỏ một tham số chưa biết bằng cách lấy điều kiện theo một thống kê đầy đủ;
- tìm một bất biến cực đại, và giải thích vì sao kiểm định F là kiểm định bất biến tốt nhất;
- biến một kiểm định tốt nhất thành một tập tin cậy, và nói rõ từ “tốt nhất” không hứa hẹn điều gì;
- chặn sai lầm của mọi kiểm định giữa hai phân phối bằng độ tương hợp, và tìm số mũ bằng bổ đề Stein.

## Kiến thức cần có

Chương 1 và 2: @def:smod-complete, @thm:smod-cumulants, @thm:smod-full-rank-complete, @thm:smod-basu, @thm:smod-conditional-family, @ex:smod-two-poisson, @ex:smod-normal-given-squares, @thm:dcsn-minimax. P2: @def:hyt-randomized, @thm:hyt-neyman-pearson, @thm:hyt-karlin-rubin, @prop:hyt-no-two-sided-ump, @thm:hyt-duality, @thm:sdist-normal-sample, @def:nlm-normal-linear-model, @def:nlm-noncentral-chi-squared, @prop:nlm-noncentral-mean, @thm:nlm-f-test. P3: @def:ldev-relative-entropy, @sec:ldev-uses, @eq:pexp-total-variation, @prop:slaw-iid-truncation. N1: @thm:intermediate-value. N6: @thm:fub-tonelli, @prop:lsp-jensen, @thm:lsp-holder, @thm:lsp-dense. N7: @thm:refl-l1-dual.

Trong chương này, $\varphi_0$ và $\Phi$ là mật độ và hàm phân phối của $N(0, 1)$, còn $\phi$ là một kiểm định. Ma trận $\mathbf{1}_n$ là ma trận đơn vị, còn $\mathbf{1}$ là vectơ $(1, \ldots, 1)$. Các số $z_\alpha$, $t_{r, \alpha}$ và $F_{q, r, \alpha}$ có xác suất $\alpha$ ở bên phải chúng.

Các chương trình nằm trong `examples/P7/umptest/`.
