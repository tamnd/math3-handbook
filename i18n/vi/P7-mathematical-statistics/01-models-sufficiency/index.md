---
title: "Mô hình thống kê, tính đủ và họ mũ"
source: content/P7-mathematical-statistics/01-models-sufficiency/index.md
source_hash: "8bce9ba7"
translator: agent
reviewed_by: ""
---

Một máy dò đếm số hạt từ một nguồn yếu trong mười giây. Ta có phải giữ lại cả mười số đếm không? Nếu chúng tuân theo phân phối Poisson với cường độ chưa biết, thì tổng của chúng là đủ. Từ tổng đó, và không cần cường độ, máy tính tạo ra mười số đếm mới có cùng phân phối với các số đếm cũ. @fig:smod-ten-counts cho thấy ba bộ số đếm như vậy.

::: figure fig:smod-ten-counts {fig=p7-smod-ten-counts width=1.0 panels=4}
(a) Mười số đếm của máy dò, với tổng $36$. (b) đến (d) Ba bộ số đếm mới. Với mỗi bộ, một chương trình đã ném $36$ hạt, mỗi hạt rơi vào một trong mười giây với cùng một xác suất.
:::

Một bản tóm tắt có tính chất này được gọi là đủ. Chương này hỏi thống kê đủ nào là ngắn nhất, những thống kê đủ nào không chứa phần thừa, và những họ phân phối nào có một thống kê đủ ngắn với mọi cỡ mẫu.

## Mục tiêu

Sau chương này, bạn có thể:

- nói được khi nào một họ phân phối có mật độ, và làm việc với các tập không đáng kể phụ thuộc vào tham số;
- dùng định lý phân tích nhân tử để quyết định một thống kê có đủ hay không, và tạo một mẫu mới từ nó;
- tìm một thống kê đủ cực tiểu từ các tỉ số của mật độ;
- viết một họ ở dạng tự nhiên, và tìm trung bình và hiệp phương sai từ lôgarit hằng số chuẩn hóa;
- chứng minh một thống kê là đầy đủ, và dùng điều này để chỉ ra rằng nó cực tiểu;
- dùng định lý Basu để chỉ ra rằng hai thống kê độc lập, không cần mật độ đồng thời;
- loại một tham số khỏi mô hình bằng cách lấy điều kiện;
- quyết định trong một họ mũ có ước lượng hợp lý cực đại hay không, và tính ước lượng đó.

## Kiến thức cần có

P2: @def:pest-sufficient, @def:pest-exponential-family, @def:pest-complete. P3: @def:cexp-regular, @thm:cexp-regular-exists, @thm:cexp-disintegration, @prop:chf-mgf-uniqueness, @prop:chf-vector-uniqueness. N2: @thm:inverse-function. N6: @thm:radn-radon-nikodym, @prop:radn-chain-rule, @thm:mct-parameter-derivative, @prop:omeas-quantile, @thm:fub-tonelli, @thm:lsp-holder, @thm:lsp-dense, @prop:lsp-riesz-subsequence. N7: @thm:hahn-separation-open.

Trong tập sách này $X$ là toàn bộ dữ liệu, với các giá trị $x$ trong không gian $\mathcal{X}$. Nếu không nói gì thêm, $\mathcal{X}$ là một tập con Borel của một không gian Euclid, cùng với các tập Borel của nó. Tham số là $\theta$, và nó thuộc một tập $\Theta$. Ta viết $P_\theta$ cho phân phối của $X$, còn $E_\theta$ và $\operatorname{Cov}_\theta$ cho kỳ vọng và ma trận hiệp phương sai theo phân phối đó. Tích vô hướng của hai vectơ là $\langle \eta, t \rangle$. Mọi lôgarit đều là lôgarit tự nhiên.

Các chương trình nằm trong `examples/P7/expfamily/`.
