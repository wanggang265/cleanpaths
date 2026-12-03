OI-7 追记独立复测证据（2026-12-03/04 深夜，督办 wangduoyu）

触发：boss「今晚就搞」指令 → 对账发现 P1-3 HSTS / P1-β BFM 两单已于 11-27 深夜
执行+核销（open-items OI-7 行 16/19/20）+ $1 live 实战过闸。本批=六天后生产独立复测。

文件：
- secheader-readback.json   security_header API 读回（enabled/2592000/无子域/无 preload，
                            modified_on=2026-11-27T14:12:41Z 与 jishi 执行记录吻合）
- botmgmt-readback.json     bot_management 读回（ai_bots_protection=block, fight_mode=false,
                            其余 toggle 与 11-27 核销基线一致）
- custom-rules-readback.json http_request_firewall_custom entrypoint 读回
                            （skip 928d995c 逐字在位 expr/params/desc MATCH + block 42aa3cad 扫描器 UA 规则）
- edge-probes.txt           生产探针 verbatim：HSTS 三页 header；GPTBot→home 403（反向判据
                            本次可达，11-27「架构不可达」结论更新=verified-bot 模型已拦裸 UA）；
                            正常 UA→home 200；GPTBot POST webhook→401、GET checkout→405
                            （S4 口径复跑 PASS，支付路径零拦截）

结论：两单维持核销态，零待办工程活。教训（skill FM9 增补）：债项对账 grep 必须用
事项专名（P1-3/HSTS/BFM），泛化状态词（待派/⏳）只命中写入时刻的快照句。
