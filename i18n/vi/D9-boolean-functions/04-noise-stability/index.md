---
title: "Độ ổn định với nhiễu và định lý Arrow"
source: content/D9-boolean-functions/04-noise-stability/index.md
source_hash: "c76927b7"
translator: agent
reviewed_by: ""
---

Máy đọc phiếu có lúc đọc sai. Chương này hỏi: một lỗi nhỏ ở mỗi đầu vào làm thay đổi giá trị của một hàm Boole thường xuyên đến mức nào? Câu trả lời là một tổng theo các mức của các trọng lượng Fourier, và các mức cao mất thông tin của chúng trước tiên. Cũng tổng đó cho xác suất của một vòng quẩn trong một cuộc bầu cử có ba ứng viên, và từ đó suy ra định lý Arrow. @fig:nstb-curves vẽ tổng này cho bốn hàm và cho giới hạn của hàm đa số.

::: figure fig:nstb-curves {fig=d9-nstb-curves width=0.85}
Độ ổn định với nhiễu (noise stability) $\operatorname{Stab}_\rho$ như một hàm của $\rho \in [-1, 1]$ với hàm độc tài $x_1$, hàm chẵn lẻ $\chi_{[3]}$, $\mathrm{Maj}_3$ và $\mathrm{Maj}_9$, và giới hạn $\frac{2}{\pi} \arcsin \rho$ (nét đứt). Mỗi đường cong là đồ thị của một hàm lẻ, vì các hàm này chỉ có trọng lượng ở các mức lẻ. Đường cong của $\mathrm{Maj}_9$ nằm gần giới hạn, trừ ở gần $\rho = \pm 1$, nơi giới hạn rất dốc.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa các cặp đầu vào tương quan với hệ số $\rho$ và toán tử nhiễu $T_\rho$, và tính $T_\rho f$, $\operatorname{Stab}_\rho[f]$ và $\operatorname{NS}_\delta[f]$ từ các hệ số Fourier;
- chứng minh rằng độ ổn định với nhiễu của hàm đa số dần tới $\frac{2}{\pi} \arcsin \rho$, bằng định lý giới hạn trung tâm trong mặt phẳng và công thức Sheppard;
- tính xác suất của một kết quả hợp lý trong một cuộc bầu cử có ba ứng viên bằng công thức Kalai, và tìm ra số $0.91226$ của Guilbaud;
- chứng minh định lý Arrow cho ba ứng viên và cho nhiều ứng viên, và chặn trọng lượng ở mức 1 của một quy tắc có ít vòng quẩn;
- chứng minh định lý Peres: mọi hàm ngưỡng tuyến tính đều có $\operatorname{NS}_\delta[f] \le \sqrt{3\delta/2}$;
- quyết định từ các trọng lượng Fourier xem một dãy hàm nhạy với nhiễu (noise sensitive) hay ổn định với nhiễu, với các hàm chẵn lẻ, các hàm bộ lạc và hàm đa số đệ quy.

## Kiến thức cần có

Bạn cần Chương 1: khai triển trong @thm:wcub-expansion, đẳng thức Plancherel và đẳng thức Parseval (@thm:wcub-parseval), các [[fourier-weight|trọng lượng]] $W^k[f]$ (@def:wcub-weight) và các hệ số của hàm đa số (@prop:wcub-majority). Bạn cần Chương 2: [[influence-of-coordinate|độ ảnh hưởng]] của các hàm tăng (@prop:infl-monotone), cận cho tổng độ ảnh hưởng trong @thm:infl-majority và [[tribes-function|hàm bộ lạc]] trong @prop:infl-tribes. Về xác suất, bạn cần bất đẳng thức Jensen (@thm:jensen) và bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz-expectation). @sec:nstb-majority dùng [[bivariate-normal-distribution|phân phối chuẩn hai chiều]] (@def:bivariate-normal, @prop:jd-bivariate-normal), định lý giới hạn trung tâm nhiều chiều (@thm:lind-multivariate, @prop:lind-gaussian-linear), [[convergence-in-distribution|hội tụ theo phân phối]] (@def:wconv-weak, @thm:wconv-mapping) và công thức Stirling (@thm:stirling).
