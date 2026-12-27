---
title: "Định lý tích chập và minimax tiệm cận địa phương"
source: content/P7-mathematical-statistics/12-convolution-theorem/index.md
source_hash: "0c0f88ed"
translator: agent
reviewed_by: ""
---

Trong giới hạn, một ước lượng cho kỳ vọng của phân phối chuẩn có thể tốt hơn trung bình mẫu tại một điểm và tốt bằng trung bình mẫu tại mọi điểm khác. Với mỗi $n$ hữu hạn, ước lượng đó kém hơn nhiều tại một số điểm ở gần điểm tốt (@fig:cvlm-hodges). Hai định lý của chương này tính đến những điểm đó.

::: figure fig:cvlm-hodges {fig=p7-cvlm-hodges width=0.8}
Số $n E_\theta (T_n - \theta)^2$ của ước lượng Hodges theo $\theta$, với $n = 25$ (nét chấm), $100$ (nét đứt) và $400$ (nét liền) giá trị từ $N(\theta, 1)$. Đối với trung bình mẫu, số này là $1$ (đường xám).
:::

## Mục tiêu

Sau chương này, bạn có thể:

- dùng hàm điểm để quyết định một ước lượng có chính quy hay không;
- tách phân phối giới hạn của một ước lượng chính quy thành phân phối chuẩn tốt nhất và nhiễu độc lập;
- so sánh các phân phối đối với mọi hàm tổn thất hình bát bằng bổ đề Anderson;
- chặn dưới rủi ro lớn nhất ở gần một điểm, cho mọi ước lượng;
- tìm hàm ảnh hưởng hiệu quả, cả khi có tham số phiền nhiễu;
- nói được một ước lượng phải trả giá thế nào cho cái lợi tại một điểm.

## Kiến thức cần có

Các chương 2 và 3: @def:dcsn-risk, @thm:dcsn-james-stein, @eq:dcsn-james-stein-risk, @eq:dcsn-poisson, @def:unbi-regular, @lem:unbi-interchange, @eq:unbi-efficient-score, @prop:unbi-nuisance, @eq:unbi-gamma, @cor:unbi-local. Các chương 5 và 6: @def:mzes-classical, @cor:mzes-mle, @eq:mzes-mle-law, @thm:mzes-one-step, @eq:mzes-one-step, @exr:mzes-gamma-shape, @def:dlth-asymptotically-linear, @eq:dlth-correlation, @ex:dlth-correlation. Các chương 10 và 11: @def:cgla-dqm, @prop:cgla-dqm-sufficient, @thm:cgla-lan, @eq:cgla-delta, @eq:cgla-lan, @cor:cgla-linear, @thm:cgla-third-lemma, @thm:cgla-representation, @prop:cgla-uniform, @thm:brvm-bayes-estimators. P2: @prop:sdist-quantile-asymptotic. P3: @thm:wconv-prokhorov, @thm:wconv-portmanteau, @thm:wconv-mapping, @thm:wconv-slutsky, @prop:wconv-ui-means, @prop:chf-vector-uniqueness, @thm:chf-levy-continuity. N1: @cor:ps-uniqueness. N6: @thm:fub-tonelli.

Trong chương này, $h$ là tham số địa phương, $\ell$ là một hàm tổn thất của sai số, còn $L$ và $M$ là các phân phối. Các hàm $\varphi_0$ và $\Phi$ là mật độ và hàm phân phối của $N(0, 1)$, còn $\varphi_L$ là hàm đặc trưng của $L$. Với các ma trận đối xứng, $A \ge B$ có nghĩa là $A - B$ nửa xác định dương.

Các chương trình nằm trong `examples/P7/efficiency/`.
