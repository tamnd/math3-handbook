---
title: "Liên hệ với N9: định luật Weyl bằng phép kẹp"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/10-trid-n9-link.md
source_hash: "863b8b8f"
translator: agent
reviewed_by: ""
---

## Hai chứng minh của định luật Weyl {#sec:trid-link-n9 link=N9}

N9 chứng minh định luật Weyl trong @thm:psv-weyl cho một miền bị chặn có biên với độ đo không. Chứng minh đó kẹp $U$ giữa các hình lập phương của một lưới nằm trong $U$, với điều kiện Dirichlet, và các hình lập phương cắt $U$, với điều kiện Neumann. Nó đếm các trị riêng của các hình lập phương bằng @lem:psv-cube (@fig:psv-bracketing). Sai số đến từ các hình lập phương cắt biên.

Chứng minh của @thm:trid-weyl-law chỉ dùng phía Dirichlet: các hình lập phương trong $U$ cho cận dưới, như trong N9, và nhân nhiệt tự do cho cận trên (@prop:trid-heat-upper), không có hình lập phương nào ở ngoài. Vì vậy nó đúng với mọi tập mở có độ đo hữu hạn, chẳng hạn tập của @ex:trid-disks. Cái giá phải trả là bước Tauber: @thm:trid-karamata không cho tốc độ hội tụ của $N(\lambda)$, trong khi @thm:trid-heat-trace có tốc độ $O(\sqrt t)$ cho vết.

| | N9, @thm:psv-weyl | chương này, @thm:trid-weyl-law |
| --- | --- | --- |
| miền | bị chặn, biên có độ đo không | mở, độ đo hữu hạn |
| cận trên | các hình lập phương Neumann | sự trội của nhân nhiệt |
| phần dư | từ các hình lập phương ở biên | chỉ có cho vết |

Bảng trong @ex:psv-count cho các hàm đếm của hình vuông và hình tròn, và @sec:trid-computing tính vết từ chính các trị riêng ấy.
