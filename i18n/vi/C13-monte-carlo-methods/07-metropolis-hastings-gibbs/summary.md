---
title: "Tóm tắt"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/summary.md
source_hash: "13e36288"
translator: agent
reviewed_by: ""
---

- Hạch Metropolis-Hastings đề xuất $y$ từ $q(x, \cdot)$ và chấp nhận nó với xác suất $\alpha(x, y)$, xác suất này chỉ cần biết $\pi$ sai khác một hằng số. Hạch này khả nghịch đối với $\pi$ với mọi đề xuất (@thm:mhgs-detailed-balance).
- Metropolis bước ngẫu nhiên với một mật độ bước bị chặn dưới gần $0$ là tối giản và không tuần hoàn, và các tập compact là tập nhỏ (@prop:mhgs-rwm-irreducible). Bộ lấy mẫu độc lập chấp nhận với xác suất $\min(1, w(y)/w(x))$ (@prop:mhgs-independence-form); một trọng số bị chặn cho điều kiện Doeblin, và một trọng số không bị chặn cho những lần ở lâu.
- Một hạch Gibbs rút một tọa độ từ phân phối có điều kiện của nó. Mỗi hạch như vậy là khả nghịch, quét tuần tự giữ $\pi$ bất biến, và quét ngẫu nhiên là khả nghịch (@prop:mhgs-gibbs-invariant).
- Hạch bổ sung dữ liệu là khả nghịch và dương, nên các tự hiệp phương sai của nó không âm (@thm:mhgs-two-block). Với phân phối chuẩn hai chiều, phương sai tiệm cận là $(1 + \rho^2)/(1 - \rho^2)$.
- Bộ lấy mẫu lát cắt là bổ sung dữ liệu với phân phối đều dưới đồ thị (@prop:mhgs-slice-invariant). Mở rộng dần và thu hẹp thay thế cho lần rút đều chính xác trên lát cắt.
- Nếu $P \succeq Q$ theo thứ tự Peskun, thì $P$ có phương sai tiệm cận nhỏ hơn (@thm:mhgs-peskun), và quy tắc Metropolis là quy tắc chấp nhận lớn nhất (@prop:mhgs-metropolis-optimal).
- Trên $\mathcal{N}(0, I_d)$ với bước $\ell/\sqrt{d}$, tỉ lệ chấp nhận tiến tới $2\Phi(-\ell/2)$ (@prop:mhgs-gaussian-acceptance), và tỉ lệ tốt nhất trong giới hạn khuếch tán là $0.234$ (@thm:mhgs-optimal-scaling, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q(x, y)$ | mật độ đề xuất | @sec:mhgs-kernel |
| $\alpha(x, y)$ | xác suất chấp nhận @eq:mhgs-alpha | @sec:mhgs-kernel |
| $r(x)$ | xác suất loại bỏ, tức là khối lượng của $P(x, \cdot)$ tại $x$ | @sec:mhgs-kernel |
| $K_i$ | hạch Gibbs của tọa độ thứ $i$ | @sec:mhgs-gibbs |
| $S(u)$ | lát cắt $\{f > u\}$ | @sec:mhgs-slice |
| $P \succeq Q$ | thứ tự Peskun | @sec:mhgs-peskun |
| $\sigma^2(f, P)$ | phương sai tiệm cận của $f$ đối với xích $P$ | @sec:mhgs-peskun |
| $\ell$ | bước đã co giãn của Metropolis bước ngẫu nhiên | @sec:mhgs-scaling |
