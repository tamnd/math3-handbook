---
title: Giải tích ma trận
source: content/A2-advanced-linear-algebra/13-matrix-analysis/index.md
source_hash: "dd338890"
translator: agent
reviewed_by: ""
---

Các chương trước đặt ra những câu hỏi chính xác: có một vectơ riêng hay không, dạng Jordan là gì. Chương này hỏi các thứ lớn đến đâu và chúng dịch chuyển bao xa. Một ma trận có thể kéo giãn một vectơ đến mức nào? Các lũy thừa của nó tăng hay giảm nhanh đến đâu? Nếu các phần tử của $A$ thay đổi một chút, nghiệm của $Ax = b$ hoặc một trị riêng của $A$ có thể dịch chuyển bao xa? Bạn thường có thể trả lời những câu hỏi này mà không cần tính các trị riêng. @fig:man-opening cho thấy ví dụ chính: sáu đĩa, vẽ từ các phần tử của một ma trận, chứa sáu trị riêng của nó.

::: figure fig:man-opening {fig=a2-man-opening width=0.95}
Các đĩa Gershgorin của một ma trận phức $6 \times 6$. Đĩa $D_i$ có tâm $a_{ii}$, và bán kính của nó là tổng độ lớn của các phần tử khác của hàng $i$. Sáu trị riêng (các chấm) nằm trong hợp của các đĩa. Hợp này có bốn phần, và chúng chứa 2, 2, 1 và 1 trị riêng, mỗi đĩa của phần đó ứng với một trị riêng.
:::

Công cụ là các chuẩn. Một chuẩn của ma trận đo độ kéo giãn của một ma trận, và bán kính phổ, độ lớn lớn nhất của một trị riêng, điều khiển các lũy thừa $A^k$ khi $k$ lớn. Với chúng, ta chặn sai số của một hệ tuyến tính bằng số điều kiện, định vị các trị riêng trong các đĩa, và so sánh các trị riêng của các ma trận Hermite bằng nguyên lý min-max. Hai mục cuối chứng minh định lý Perron và Frobenius về các ma trận không âm, định lý mà A1 đã dùng cho xích Markov mà không chứng minh, và tìm tốc độ một xích tiến tới trạng thái dừng của nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính các chuẩn $\lVert A \rVert_1$, $\lVert A \rVert_2$ và $\lVert A \rVert_\infty$ của một ma trận, và dùng chúng để chặn bán kính phổ;
- quyết định từ $\rho(A)$ xem $A^k \to 0$ hay không, và nghịch đảo $I - A$ bằng một chuỗi;
- chặn sai số của một nghiệm tính được của $Ax = b$ bằng số điều kiện và phần dư;
- định vị các trị riêng bằng các đĩa Gershgorin, và chặn sự dịch chuyển của chúng dưới một nhiễu;
- dùng nguyên lý min-max để so sánh các trị riêng của các ma trận Hermite;
- tìm nghiệm Perron và vectơ Perron của một ma trận không âm bất khả quy, và tốc độ hội tụ của một xích Markov.

## Kiến thức cần có

Từ N1 bạn cần dãy, giới hạn và chuỗi, cùng với chuỗi hình học và tiêu chuẩn so sánh. Từ A1 bạn cần [[spectral-norm|chuẩn phổ]] và [[frobenius-norm|chuẩn Frobenius]] cùng các công thức của chúng theo các giá trị kỳ dị (@def:spectral-norm, @def:frobenius-norm, @thm:norm-sigma), [[condition-number|số điều kiện]] (@def:condition-number), [[rayleigh-quotient|thương Rayleigh]] (@thm:rayleigh), và [[markov-chain|xích Markov]] cùng định lý Perron (@def:stochastic-matrix, @def:regular-chain, @thm:perron-positive).

Từ Chương 6 bạn cần dạng Jordan và các lũy thừa của một khối Jordan (@prop:jor-power). Từ Chương 8 và Chương 9 bạn cần chuyển vị liên hợp $A^*$, các ma trận Hermite và các trị riêng thực của chúng (@def:cip-self-adjoint, @thm:cip-self-adjoint-real), dạng Schur (@thm:spec-schur), và định lý phổ (@thm:spec-complex).
