---
title: "Xích Markov trên không gian tổng quát"
source: content/C13-monte-carlo-methods/06-general-state-chains/index.md
source_hash: "6e3bb3c7"
translator: agent
reviewed_by: ""
---

Một xích Markov có mật độ, như xích AR(1), không thăm điểm nào hai lần. Vì thế các lần quay lại một trạng thái, vốn là động lực của lý thuyết xích đếm được, không còn nữa. Chương này đặt một đồng xu vào chỗ của chúng. Khi xích ở trong một tập nhỏ, một đồng xu với xác suất $\varepsilon$ làm cho trạng thái kế tiếp độc lập với quá khứ. Các thời điểm của những lần bắt đầu lại này cắt quỹ đạo thành các chu kỳ i.i.d. Các chu kỳ cho ta phân phối bất biến và định lý ergodic. Dưới điều kiện Doeblin, một phép ghép cặp cho một cận hình học của khoảng cách đến phân phối bất biến.

::: figure fig:gssc-opening {fig=c13-gssc-opening width=0.95}
(a) 300 bước đầu tiên của xích AR(1) $X_{n+1} = 0.9 X_n + \sqrt{0.19} \, \xi_{n+1}$ xuất phát từ $X_0 = 3$, cùng dải $[-1, 1]$. (b) Trung bình chạy của $X_k^2$ trên $10^6$ bước theo $\log_{10} n$, cùng giới hạn $1$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra rằng một phân phối là bất biến đối với một hạch trên một không gian tổng quát, trực tiếp hoặc bằng cân bằng chi tiết;
- tìm một tập nhỏ và hằng số chặn dưới của nó cho một xích có mật độ;
- dựng xích tách của một xích có một tập nhỏ, và chứng minh rằng tọa độ thứ nhất của nó là xích ban đầu;
- chứng minh rằng các chu kỳ giữa các thời điểm tái sinh là i.i.d., và viết phân phối bất biến dưới dạng một trung bình trên một chu kỳ;
- chứng minh định lý ergodic cho một xích có một tập nhỏ và thời gian quay lại trung bình hữu hạn, và chặn thời điểm quay lại bằng một hàm độ trôi;
- chứng minh cận hình học của Doeblin bằng ghép cặp, và giải thích vì sao sự hội tụ của các phân phối cần tính không tuần hoàn, còn định lý ergodic thì không.

## Kiến thức cần có

Từ P3, bạn cần [[markov-kernel|hạch Markov]] và [[canonical-markov-chain|xích chính tắc]] của @def:mkv-canonical, được dựng bằng định lý Ionescu-Tulcea (@thm:mkv-ionescu-tulcea), cùng [[strong-markov-property|tính Markov mạnh]] (@thm:mkv-strong-markov) và luật mạnh (@prop:slaw-iid-truncation). Từ P4, bạn cần lý thuyết đếm được: các chuyến đi của @prop:cmc-excursions-iid, [[invariant-measure-chain|độ đo bất biến]] của @thm:cmc-invariant-measure, [[markov-chain-ergodic-theorem|định lý ergodic]] @thm:cmc-ergodic, và tốc độ @eq:renw-rate của một quá trình đổi mới. Từ P1, bạn cần [[total-variation-distance|khoảng cách biến phân toàn phần]] (@def:total-variation) và bất đẳng thức ghép cặp (@lem:coupling-inequality). Chương này không dùng chương nào trước đó của cuốn sách này.
