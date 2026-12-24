---
title: "Tính đầy đủ tiệm cận"
source: content/N12-spectral-theory/12-scattering/04-scat-completeness.md
source_hash: "b58158ba"
translator: agent
reviewed_by: ""
---

Theo @thm:scat-intertwining, các trạng thái $\Omega_\pm \varphi$ nằm trong $\mathcal{H}_{ac}(H)$. Câu hỏi của @sec:scat-opening là có phải mọi trạng thái trong không gian này đều có dạng đó không.

::: definition def:scat-complete (Tính đầy đủ tiệm cận)
Cho $H_0$ có phổ thuần túy liên tục tuyệt đối và giả sử $\Omega_\pm$ tồn tại. Hai toán tử này là đầy đủ nếu $\operatorname{ran} \Omega_+ = \operatorname{ran} \Omega_- = \mathcal{H}_{ac}(H)$. Tính chất này là **tính đầy đủ tiệm cận**.
:::

Sự tồn tại là một mệnh đề về chuyển động tự do, và phương pháp Cook chỉ cần các ước lượng của $e^{-itH_0}$. Tính đầy đủ là một mệnh đề về mọi trạng thái của $H$, và nó khó hơn nhiều. Có ba định lý cho tính chất này, và ta phát biểu chúng không kèm chứng minh.

::: theorem thm:scat-kato-rosenblum (Kato và Rosenblum)
Cho $H_0$ có phổ thuần túy liên tục tuyệt đối, và cho $H - H_0$ bị chặn và thuộc lớp vết (@def:cst-trace-class). Khi đó $\Omega_\pm(H, H_0)$ tồn tại và đầy đủ.
:::

Chứng minh so sánh $H$ và $H_0$ qua các giải thức của chúng và dùng sự kiện là lớp vết đủ nhỏ để giữ nguyên $\mathcal{H}_{ac}$. Ở dạng tổng quát, định lý nói rằng $\operatorname*{s-lim}_{t \to \pm \infty} e^{itA} e^{-itB} P_{ac}(B)$ tồn tại mỗi khi $A - B$ thuộc lớp vết [@kato1957; @rosenblum1957]. Giả thiết này đối xứng, nên điều đó cũng đúng cho cặp $(H_0, H)$, và quy tắc dây chuyền của @exr:scat-chain-rule biến nó thành tính đầy đủ. Định lý không áp dụng được cho $-\Delta + V$, vì một toán tử nhân không bao giờ compact trừ khi nó bằng $0$.

::: theorem thm:scat-agmon-kato-kuroda (Agmon, Kato và Kuroda)
Cho $V$ thực và $|V(x)| \le C (1 + |x|)^{-\beta}$ trên $\mathbb{R}^n$ với $\beta > 1$. Khi đó $\Omega_\pm(-\Delta + V, -\Delta)$ tồn tại và đầy đủ, và $-\Delta + V$ không có phổ kỳ dị liên tục.
:::

Chứng minh này nghiên cứu giải thức $R_H(\lambda \pm i0)$ ở gần nửa trục dương, trên các không gian có trọng [@agmon1975; @reedsimon1979]. Enss thì cho một chứng minh của tính đầy đủ dựa trên sự tiến triển theo thời gian [@enss1978]. Trong không gian pha, ông tách một trạng thái của $\mathcal{H}_c(H)$ thành một phần đi ra và một phần đi vào. Trên phần đi ra, $V$ nhỏ và chuyển động tự do gần với chuyển động thực sự, còn phần đi vào có một quá khứ tự do. Định lý RAGE (@thm:ston-rage) cung cấp các thời điểm mà tại đó trạng thái ở rất xa.

Cùng với định lý RAGE, tính đầy đủ có một ý nghĩa dễ hiểu. Giả sử $\Omega_\pm$ đầy đủ và $\mathcal{H}_{sc}(H) = 0$. Theo @thm:spbd-spectral-subspaces,
$$ \mathcal{H} = \mathcal{H}_{pp}(H) \oplus \operatorname{ran} \Omega_+ = \mathcal{H}_{pp}(H) \oplus \operatorname{ran} \Omega_- . $$
Do đó mọi trạng thái đều có dạng $\psi = \psi_b + \Omega_+ \varphi_+$, trong đó $\psi_b$ là một tổng các trạng thái liên kết. Sai khác những sai số nhỏ, chuyển động của tổng này ở lại trong các miền bị chặn, và
$$ \lVert e^{-itH} \psi - e^{-itH} \psi_b - e^{-itH_0} \varphi_+ \rVert \to 0 \qquad (t \to \infty) . $$
Mọi trạng thái là tổng của một trạng thái liên kết và một trạng thái tán xạ, và không thể xảy ra điều gì khác. Với giếng $-2 \operatorname{sech}^2 x$ của @ex:ston-sech-well, đây chính là sự kiện mà ví dụ đó đã lấy từ chương này. Theo @thm:scat-agmon-kato-kuroda, $\mathcal{H}_c = \mathcal{H}_{ac} = \operatorname{ran} \Omega_\pm$, và $\mathcal{H}_{pp}$ được sinh bởi $\operatorname{sech} x$, vì $-1$ là trị riêng duy nhất và nó đơn (@prop:scat-sech-bound-state).

::: check chk:scat-completeness
1. Cho $\Omega_\pm$ đầy đủ và cho $H$ không có trị riêng và không có phổ kỳ dị liên tục. Các toán tử $\Omega_\pm$ có unita không?
2. Vì sao định lý Kato-Rosenblum không áp dụng được cho $-\Delta + V$?
:::
