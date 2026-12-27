---
title: "Lý thuyết quyết định: rủi ro, tính chấp nhận được, quy tắc Bayes và quy tắc minimax"
source: content/P7-mathematical-statistics/02-decision-theory/index.md
source_hash: "f5d2336b"
translator: agent
reviewed_by: ""
---

Một đồng xu với xác suất ngửa $p$ chưa biết cho $X$ mặt ngửa trong mười lần tung. Ước lượng thường dùng của $p$ là $X/10$. Một ước lượng khác là $(X + 1.58)/13.16$, và nó kéo tỉ lệ mặt ngửa về phía $\frac12$. @fig:dcsn-two-risks cho thấy sai số bình phương trung bình của hai ước lượng. Không đường nào nằm dưới đường kia với mọi $p$. Vậy ước lượng nào tốt hơn?

::: figure fig:dcsn-two-risks {fig=p7-dcsn-two-risks width=0.8}
Sai số bình phương trung bình của hai ước lượng của xác suất ngửa $p$ sau mười lần tung. Đường cong ứng với $X/10$. Giá trị lớn nhất của nó là $0.025$. Đường nằm ngang ở độ cao $0.01443$ ứng với $(X + \frac12 \sqrt{10})/(10 + \sqrt{10})$. Hai sai số bằng nhau tại $p = 0.1749$ và tại $p = 0.8251$ (các chấm).
:::

Chương này cho từ “tốt nhất” ba nghĩa. Với một quy tắc chấp nhận được, không có quy tắc nào khác tốt ít nhất bằng nó ở mọi nơi và tốt hơn ở một nơi nào đó. Một quy tắc Bayes có sai số trung bình nhỏ nhất với một phân phối tiên nghiệm cho trước của tham số. Một quy tắc minimax có sai số lớn nhất nhỏ nhất có thể.

Chương này cũng có một điều bất ngờ. Với trung bình của ba biến chuẩn trở lên, chính các quan sát không phải là một ước lượng chấp nhận được, nếu ta tính tổng sai số bình phương.

## Mục tiêu

Sau chương này, bạn có thể:

- tính rủi ro của một ước lượng hay một kiểm định, và cải thiện nó bằng một thống kê đủ;
- tìm một quy tắc Bayes từ phân phối hậu nghiệm, và nói được khi nào nó chấp nhận được;
- dùng các phân phối tiên nghiệm để chứng minh rằng một quy tắc là minimax hay chấp nhận được;
- tính rủi ro của một quy tắc co bằng đồng nhất thức Stein, và dùng một quy tắc như vậy với dữ liệu;
- vẽ tập rủi ro của một kiểm định giữa hai phân phối, và đọc ra từ đó một quy tắc minimax;
- tìm ước lượng đẳng biến tốt nhất của một tham số vị trí;
- tính một tiên nghiệm bất lợi nhất bằng cách chơi lặp lại, với một cận cho sai số.

## Kiến thức cần có

Chương 1: @def:smod-sufficient, @prop:smod-simulate, @lem:smod-regular-vector. P2: @def:conj-bayes-estimator, @thm:conj-beta-binomial, @thm:conj-normal-normal, @prop:conj-posterior-median, @prop:nlm-noncentral-mean. P1: @lem:lln-hoeffding-lemma. P3: @thm:cexp-disintegration, @prop:cexp-best-predictor. N6: @thm:fub-tonelli, @thm:fub-fubini, @thm:mct-dominated, @thm:ldiff-ftc. N7: @thm:hahn-separation-open. N2: @thm:bolzano-weierstrass-rn.

Trong chương này $\pi$ là một phân phối tiên nghiệm, còn $\pi$ không có đối số trong công thức của một mật độ là số $3.14159\ldots$. Số chiều của một trung bình chuẩn là $d$. Ma trận $\mathbf{1}_d$ là ma trận đơn vị, và $\varphi_0$ là mật độ của $N(0, 1)$. Độ dài của một vectơ là $\lvert x \rvert$.

Các chương trình nằm trong `examples/P7/risk/`.
