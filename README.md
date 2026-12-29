Last updated: 2026-12-15

# مكتبة testgres للغة APL

مكتبة testgres للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `testgres`.

## التثبيت

```
عمار مكتبة تحميل testgres
```

أو من داخل مشروعك:

```apl
استورد testgres
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `testgres`، فلازم تكون متسطبة:

```
pip install testgres
```

## الكلمات اللي بتضيفها

**201 عنصراً عربياً** (الدوال: 147، الثوابت: 54).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيستجريس_إعداد_اسحب_إعداد` | `testgres.config.pop_config` | دالة |
| `تيستجريس_إعداد_بوش_إعداد` | `testgres.config.push_config` | دالة |
| `تيستجريس_إعداد_جلوبال_إعداد` | `testgres.config.GlobalConfig` | دالة |
| `تيستجريس_إعداد_جلوبال_إعداد_انسخ` | `testgres.config.GlobalConfig.copy` | دالة |
| `تيستجريس_إعداد_جلوبال_إعداد_حدّث` | `testgres.config.GlobalConfig.update` | دالة |
| `تيستجريس_إعداد_جلوبال_إعداد_ضبط_وس_وبس` | `testgres.config.GlobalConfig.set_os_ops` | دالة |
| `تيستجريس_إعداد_جلوبال_إعداد_عناصر` | `testgres.config.GlobalConfig.items` | دالة |
| `تيستجريس_إعداد_جلوبال_إعداد_مفاتيح` | `testgres.config.GlobalConfig.keys` | دالة |
| `تيستجريس_إعداد_سكوبيد_إعداد` | `testgres.config.scoped_config` | دالة |
| `تيستجريس_إعداد_كونفيجور_تيستجريس` | `testgres.config.configure_testgres` | دالة |
| `تيستجريس_ابي_جلب_جديد_نود` | `testgres.api.get_new_node` | دالة |
| `تيستجريس_ابي_جلب_ريموت_نود` | `testgres.api.get_remote_node` | دالة |
| `تيستجريس_باكوب_نود_باكوب` | `testgres.backup.NodeBackup` | دالة |
| `تيستجريس_باكوب_نود_باكوب_سباون_بريماري` | `testgres.backup.NodeBackup.spawn_primary` | دالة |
| `تيستجريس_باكوب_نود_باكوب_سباون_ريبليكا` | `testgres.backup.NodeBackup.spawn_replica` | دالة |
| `تيستجريس_باكوب_نود_باكوب_كلينوب` | `testgres.backup.NodeBackup.cleanup` | دالة |
| `تيستجريس_بوبسوب_بوبليكاتيون` | `testgres.pubsub.Publication` | دالة |
| `تيستجريس_بوبسوب_بوبليكاتيون_أسقط` | `testgres.pubsub.Publication.drop` | دالة |
| `تيستجريس_بوبسوب_بوبليكاتيون_أضف_تابليس` | `testgres.pubsub.Publication.add_tables` | دالة |
| `تيستجريس_بوبسوب_سوبسكريبتيون` | `testgres.pubsub.Subscription` | دالة |
| `تيستجريس_بوبسوب_سوبسكريبتيون_أسقط` | `testgres.pubsub.Subscription.drop` | دالة |
| `تيستجريس_بوبسوب_سوبسكريبتيون_ديسابل` | `testgres.pubsub.Subscription.disable` | دالة |
| `تيستجريس_بوبسوب_سوبسكريبتيون_ريفريش` | `testgres.pubsub.Subscription.refresh` | دالة |
| `تيستجريس_بوبسوب_سوبسكريبتيون_كاتشوب` | `testgres.pubsub.Subscription.catchup` | دالة |
| `تيستجريس_بوبسوب_سوبسكريبتيون_ينابل` | `testgres.pubsub.Subscription.enable` | دالة |
| `تيستجريس_بورت_ماناجير_بورت_ماناجير` | `testgres.port_manager.PortManager` | دالة |
| `تيستجريس_بورت_ماناجير_بورت_ماناجير_ريسيرف_بورت` | `testgres.port_manager.PortManager.reserve_port` | دالة |
| `تيستجريس_بورت_ماناجير_بورت_ماناجير_ريليس_بورت` | `testgres.port_manager.PortManager.release_port` | دالة |
| `تيستجريس_بوستجريس_كونفيجوراتيون_يكسيبتيونس_بوستجريس_إعداد_استثناء` | `testgres.postgres_configuration.exceptions.PostgresConfigException` | دالة |
| `تيستجريس_بوستجريس_كونفيجوراتيون_يكسيبتيونس_بوستجريس_إعداد_استثناء_أساس` | `testgres.postgres_configuration.exceptions.PostgresConfigExceptionBase` | دالة |
| `تيستجريس_بوستجريس_كونفيجوراتيون_يكسيبتيونس_بوستجريس_إعداد_بوج_تشيك_استثناء` | `testgres.postgres_configuration.exceptions.PostgresConfigBugCheckException` | دالة |
| `تيستجريس_ديفاولتس_افتراضي_دبنام` | `testgres.defaults.default_dbname` | دالة |
| `تيستجريس_ديفاولتس_افتراضي_وسيرنام` | `testgres.defaults.default_username` | دالة |
| `تيستجريس_ديفاولتس_افتراضي_وسيرنام_2` | `testgres.defaults.default_username2` | دالة |
| `تيستجريس_ديفاولتس_جينيرات_اب_اسم` | `testgres.defaults.generate_app_name` | دالة |
| `تيستجريس_ديفاولتس_جينيرات_سيستيم_يد` | `testgres.defaults.generate_system_id` | دالة |
| `تيستجريس_ديكوراتورس_بوسيتيونال_ارجس_هاك` | `testgres.decorators.positional_args_hack` | دالة |
| `تيستجريس_ديكوراتورس_ميثود_مزخرف` | `testgres.decorators.method_decorator` | دالة |
| `تيستجريس_ذاكرة_مؤقتة_مخزّن_ينيتدب` | `testgres.cache.cached_initdb` | دالة |
| `تيستجريس_ريس_خطأ_ريس_خطأ` | `testgres.raise_error.RaiseError` | دالة |
| `تيستجريس_ريس_خطأ_ريس_خطأ_بج_كتل_ريتورنس_ا_زيرو_بيد` | `testgres.raise_error.RaiseError.pg_ctl_returns_a_zero_pid` | دالة |
| `تيستجريس_ريس_خطأ_ريس_خطأ_بج_كتل_ريتورنس_ان_ونيكسبيكتيد_نص` | `testgres.raise_error.RaiseError.pg_ctl_returns_an_unexpected_string` | دالة |
| `تيستجريس_ريس_خطأ_ريس_خطأ_بج_كتل_ريتورنس_ان_يمبتي_نص` | `testgres.raise_error.RaiseError.pg_ctl_returns_an_empty_string` | دالة |
| `تيستجريس_ريس_خطأ_ريس_خطأ_فونكتيون_ديد_مولتيبل_محاولات_ويثاوت_ستابل_نتيجة` | `testgres.raise_error.RaiseError.function_did_multiple_attempts_without_stable_result` | دالة |
| `تيستجريس_ريس_خطأ_ريس_خطأ_ميثود_هل_نوت_يمبليمينتيد` | `testgres.raise_error.RaiseError.method_is_not_implemented` | دالة |
| `تيستجريس_ريس_خطأ_ريس_خطأ_نود_ير_كانت_كيل` | `testgres.raise_error.RaiseError.node_err__cant_kill` | دالة |
| `تيستجريس_ريس_خطأ_ريس_خطأ_نود_ير_كانت_ينوميرات_تشيلد_بروسيسيس` | `testgres.raise_error.RaiseError.node_err__cant_enumerate_child_processes` | دالة |
| `تيستجريس_ستاندبي_أول` | `testgres.standby.First` | دالة |
| `تيستجريس_ستاندبي_أي` | `testgres.standby.Any` | دالة |
| `تيستجريس_لوجير_تيستجريس_لوجير` | `testgres.logger.TestgresLogger` | دالة |
| `تيستجريس_لوجير_تيستجريس_لوجير_إيقاف` | `testgres.logger.TestgresLogger.stop` | دالة |
| `تيستجريس_لوجير_تيستجريس_لوجير_شغّل` | `testgres.logger.TestgresLogger.run` | دالة |
| `تيستجريس_نود_اب_نود_اب` | `testgres.node_app.NodeApp` | دالة |
| `تيستجريس_نود_اب_نود_اب_ماك_سيمبل` | `testgres.node_app.NodeApp.make_simple` | دالة |
| `تيستجريس_نود_اب_نود_اب_ماك_يمبتي` | `testgres.node_app.NodeApp.make_empty` | دالة |
| `تيستجريس_نود_بروسيس_بروكسي` | `testgres.node.ProcessProxy` | دالة |
| `تيستجريس_نود_بوستجريس_نود` | `testgres.node.PostgresNode` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ألحق_كونف` | `testgres.node.PostgresNode.append_conf` | دالة |
| `تيستجريس_نود_بوستجريس_نود_إيقاف` | `testgres.node.PostgresNode.stop` | دالة |
| `تيستجريس_نود_بوستجريس_نود_افتراضي_كونف` | `testgres.node.PostgresNode.default_conf` | دالة |
| `تيستجريس_نود_بوستجريس_نود_باكوب` | `testgres.node.PostgresNode.backup` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بج_كتل` | `testgres.node.PostgresNode.pg_ctl` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بجبينتش` | `testgres.node.PostgresNode.pgbench` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بجبينتش_تابل_تشيكسومس` | `testgres.node.PostgresNode.pgbench_table_checksums` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بجبينتش_شغّل` | `testgres.node.PostgresNode.pgbench_run` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بجبينتش_ويث_انتظار` | `testgres.node.PostgresNode.pgbench_with_wait` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بجبينتش_ينيت` | `testgres.node.PostgresNode.pgbench_init` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بدء` | `testgres.node.PostgresNode.start` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بدء_2` | `testgres.node.PostgresNode.start2` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بروموت` | `testgres.node.PostgresNode.promote` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بسقل` | `testgres.node.PostgresNode.psql` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بوبليش` | `testgres.node.PostgresNode.publish` | دالة |
| `تيستجريس_نود_بوستجريس_نود_بول_كويري_ونتيل` | `testgres.node.PostgresNode.poll_query_until` | دالة |
| `تيستجريس_نود_بوستجريس_نود_تابل_تشيكسوم` | `testgres.node.PostgresNode.table_checksum` | دالة |
| `تيستجريس_نود_بوستجريس_نود_جلب_كونترول_بيانات` | `testgres.node.PostgresNode.get_control_data` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ريبليكات` | `testgres.node.PostgresNode.replicate` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ريستارت` | `testgres.node.PostgresNode.restart` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ريستور` | `testgres.node.PostgresNode.restore` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ريلود` | `testgres.node.PostgresNode.reload` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ريليس_ريساورسيس` | `testgres.node.PostgresNode.release_resources` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ساف_بسقل` | `testgres.node.PostgresNode.safe_psql` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ستاتوس` | `testgres.node.PostgresNode.status` | دالة |
| `تيستجريس_نود_بوستجريس_نود_سجل_ريدير` | `testgres.node.PostgresNodeLogReader` | دالة |
| `تيستجريس_نود_بوستجريس_نود_سجل_ريدير_اقرأ` | `testgres.node.PostgresNodeLogReader.read` | دالة |
| `تيستجريس_نود_بوستجريس_نود_سلو_بدء` | `testgres.node.PostgresNode.slow_start` | دالة |
| `تيستجريس_نود_بوستجريس_نود_سوبسكريب` | `testgres.node.PostgresNode.subscribe` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ضبط_اوتو_كونف` | `testgres.node.PostgresNode.set_auto_conf` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ضبط_سينتشروناوس_ستاندبيس` | `testgres.node.PostgresNode.set_synchronous_standbys` | دالة |
| `تيستجريس_نود_بوستجريس_نود_فري_بورت` | `testgres.node.PostgresNode.free_port` | دالة |
| `تيستجريس_نود_بوستجريس_نود_فرّغ` | `testgres.node.PostgresNode.dump` | دالة |
| `تيستجريس_نود_بوستجريس_نود_كاتشوب` | `testgres.node.PostgresNode.catchup` | دالة |
| `تيستجريس_نود_بوستجريس_نود_كلون_ويث_جديد_اسم_اند_أساس_دير` | `testgres.node.PostgresNode.clone_with_new_name_and_base_dir` | دالة |
| `تيستجريس_نود_بوستجريس_نود_كلينوب` | `testgres.node.PostgresNode.cleanup` | دالة |
| `تيستجريس_نود_بوستجريس_نود_كونيكت` | `testgres.node.PostgresNode.connect` | دالة |
| `تيستجريس_نود_بوستجريس_نود_كيل` | `testgres.node.PostgresNode.kill` | دالة |
| `تيستجريس_نود_بوستجريس_نود_وبجراد_فروم` | `testgres.node.PostgresNode.upgrade_from` | دالة |
| `تيستجريس_نود_بوستجريس_نود_وتيلس` | `testgres.node.PostgresNodeUtils` | دالة |
| `تيستجريس_نود_بوستجريس_نود_وتيلس_ديتيكت_بورت_كونفليكت` | `testgres.node.PostgresNodeUtils.detect_port_conflict` | دالة |
| `تيستجريس_نود_بوستجريس_نود_يكسيكوت` | `testgres.node.PostgresNode.execute` | دالة |
| `تيستجريس_نود_بوستجريس_نود_ينيت` | `testgres.node.PostgresNode.init` | دالة |
| `تيستجريس_نود_حالة_بوستجريس_نود_حالة` | `testgres.node_state.PostgresNodeState` | دالة |
| `تيستجريس_وتيلس_بارس_بج_فيرسيون` | `testgres.utils.parse_pg_version` | دالة |
| `تيستجريس_وتيلس_بج_فير` | `testgres.utils.PgVer` | دالة |
| `تيستجريس_وتيلس_جلب_بج_إعداد` | `testgres.utils.get_pg_config` | دالة |
| `تيستجريس_وتيلس_جلب_بج_إعداد_2` | `testgres.utils.get_pg_config2` | دالة |
| `تيستجريس_وتيلس_جلب_بج_فيرسيون` | `testgres.utils.get_pg_version` | دالة |
| `تيستجريس_وتيلس_جلب_بج_فيرسيون_2` | `testgres.utils.get_pg_version2` | دالة |
| `تيستجريس_وتيلس_جلب_بج_نود_حالة` | `testgres.utils.get_pg_node_state` | دالة |
| `تيستجريس_وتيلس_جلب_بين_دير` | `testgres.utils.get_bin_dir` | دالة |
| `تيستجريس_وتيلس_جلب_بين_مسار` | `testgres.utils.get_bin_path` | دالة |
| `تيستجريس_وتيلس_جلب_بين_مسار_2` | `testgres.utils.get_bin_path2` | دالة |
| `تيستجريس_وتيلس_خيارات_نص` | `testgres.utils.options_string` | دالة |
| `تيستجريس_وتيلس_كلين_عند_خطأ` | `testgres.utils.clean_on_error` | دالة |
| `تيستجريس_وتيلس_ملف_ذيل` | `testgres.utils.file_tail` | دالة |
| `تيستجريس_وتيلس_يبرينت` | `testgres.utils.eprint` | دالة |
| `تيستجريس_وتيلس_يكسيكوت_وتيليتي` | `testgres.utils.execute_utility` | دالة |
| `تيستجريس_وتيلس_يكسيكوت_وتيليتي_2` | `testgres.utils.execute_utility2` | دالة |
| `تيستجريس_وتيلس_يكسيكوت_وتيليتي_3` | `testgres.utils.execute_utility3` | دالة |
| `تيستجريس_وتيلس_ينتيرنال_ريسيرف_بورت` | `testgres.utils.internal__reserve_port` | دالة |
| `تيستجريس_وتيلس_ينتيرنال_ريليس_بورت` | `testgres.utils.internal__release_port` | دالة |
| `تيستجريس_يكسيبتيونس_إيقاف_نود_استثناء` | `testgres.exceptions.StopNodeException` | دالة |
| `تيستجريس_يكسيبتيونس_باكوب_استثناء` | `testgres.exceptions.BackupException` | دالة |
| `تيستجريس_يكسيبتيونس_بدء_نود_استثناء` | `testgres.exceptions.StartNodeException` | دالة |
| `تيستجريس_يكسيبتيونس_بورت_فور_استثناء` | `testgres.exceptions.PortForException` | دالة |
| `تيستجريس_يكسيبتيونس_كاتش_وب_استثناء` | `testgres.exceptions.CatchUpException` | دالة |
| `تيستجريس_يكسيبتيونس_كويري_استثناء` | `testgres.exceptions.QueryException` | دالة |
| `تيستجريس_يكسيبتيونس_كويري_مهلة_استثناء` | `testgres.exceptions.QueryTimeoutException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_استثناء` | `testgres.exceptions.NodeException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_اري_كونتينت_نوت_سوبورتيد_استثناء` | `testgres.exceptions.NodeConnectionArrayContentNotSupportedException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_استثناء` | `testgres.exceptions.NodeConnectionException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_بروجرامينج_استثناء` | `testgres.exceptions.NodeConnectionProgrammingException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_بيانات_استثناء` | `testgres.exceptions.NodeConnectionDataException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_ترانساكتيون_رولباك_استثناء` | `testgres.exceptions.NodeConnectionTransactionRollbackException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_داتاباس_استثناء` | `testgres.exceptions.NodeConnectionDatabaseException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_كويري_كانسيليد_استثناء` | `testgres.exceptions.NodeConnectionQueryCanceledException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_نوت_سوبورتيد_استثناء` | `testgres.exceptions.NodeConnectionNotSupportedException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_وبيراتيونال_استثناء` | `testgres.exceptions.NodeConnectionOperationalException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_ينتيجريتي_استثناء` | `testgres.exceptions.NodeConnectionIntegrityException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_ينتيرفاك_استثناء` | `testgres.exceptions.NodeConnectionInterfaceException` | دالة |
| `تيستجريس_يكسيبتيونس_نود_كونيكتيون_ينتيرنال_استثناء` | `testgres.exceptions.NodeConnectionInternalException` | دالة |
| `تيستجريس_يكسيبتيونس_ينيت_نود_استثناء` | `testgres.exceptions.InitNodeException` | دالة |
| `تيستجريس_ينومس_X_سجل_ميثود` | `testgres.enums.XLogMethod` | دالة |
| `تيستجريس_ينومس_بروسيس_نوع` | `testgres.enums.ProcessType` | دالة |
| `تيستجريس_ينومس_بروسيس_نوع_فروم_بروسيس` | `testgres.enums.ProcessType.from_process` | دالة |
| `تيستجريس_ينومس_فرّغ_فورمات` | `testgres.enums.DumpFormat` | دالة |
| `تيستجريس_ينومس_نود_ستاتوس` | `testgres.enums.NodeStatus` | دالة |
| `تيستجريس_ينومس_يسولاتيون_ليفيل` | `testgres.enums.IsolationLevel` | دالة |
| `تيستجريس_إعداد_TMP_CACHE` | `testgres.config.TMP_CACHE` | ثابت |
| `تيستجريس_باكوب_DATA_DIR` | `testgres.backup.DATA_DIR` | ثابت |
| `تيستجريس_باكوب_PG_CONF_FILE` | `testgres.backup.PG_CONF_FILE` | ثابت |
| `تيستجريس_باكوب_TMP_NODE` | `testgres.backup.TMP_NODE` | ثابت |
| `تيستجريس_باكوب_TMP_باكوب` | `testgres.backup.TMP_BACKUP` | ثابت |
| `تيستجريس_باكوب_باكوب_LOG_FILE` | `testgres.backup.BACKUP_LOG_FILE` | ثابت |
| `تيستجريس_بوبسوب_لوجيكال_REPL_MAX_كاتشوب_محاولات` | `testgres.pubsub.LOGICAL_REPL_MAX_CATCHUP_ATTEMPTS` | ثابت |
| `تيستجريس_ذاكرة_مؤقتة_XLOG_كونترول_FILE` | `testgres.cache.XLOG_CONTROL_FILE` | ثابت |
| `تيستجريس_كونستس_DATA_DIR` | `testgres.consts.DATA_DIR` | ثابت |
| `تيستجريس_كونستس_HBA_CONF_FILE` | `testgres.consts.HBA_CONF_FILE` | ثابت |
| `تيستجريس_كونستس_LOGS_DIR` | `testgres.consts.LOGS_DIR` | ثابت |
| `تيستجريس_كونستس_MAX_WAL_سينديرس` | `testgres.consts.MAX_WAL_SENDERS` | ثابت |
| `تيستجريس_كونستس_MAX_ريبليكاتيون_SLOTS` | `testgres.consts.MAX_REPLICATION_SLOTS` | ثابت |
| `تيستجريس_كونستس_MAX_لوجيكال_ريبليكاتيون_وركيرس` | `testgres.consts.MAX_LOGICAL_REPLICATION_WORKERS` | ثابت |
| `تيستجريس_كونستس_MAX_وركير_بروسيسيس` | `testgres.consts.MAX_WORKER_PROCESSES` | ثابت |
| `تيستجريس_كونستس_PG_AUTO_CONF_FILE` | `testgres.consts.PG_AUTO_CONF_FILE` | ثابت |
| `تيستجريس_كونستس_PG_CONF_FILE` | `testgres.consts.PG_CONF_FILE` | ثابت |
| `تيستجريس_كونستس_PG_CTL_ستاتوس_BAD_داتادير` | `testgres.consts.PG_CTL__STATUS__BAD_DATADIR` | ثابت |
| `تيستجريس_كونستس_PG_CTL_ستاتوس_NODE_IS_ستوبيد` | `testgres.consts.PG_CTL__STATUS__NODE_IS_STOPPED` | ثابت |
| `تيستجريس_كونستس_PG_CTL_ستاتوس_OK` | `testgres.consts.PG_CTL__STATUS__OK` | ثابت |
| `تيستجريس_كونستس_PG_CTL_ستاتوس_فيليد` | `testgres.consts.PG_CTL__STATUS__FAILED` | ثابت |
| `تيستجريس_كونستس_PG_LOG_FILE` | `testgres.consts.PG_LOG_FILE` | ثابت |
| `تيستجريس_كونستس_PG_PID_FILE` | `testgres.consts.PG_PID_FILE` | ثابت |
| `تيستجريس_كونستس_TMP_CACHE` | `testgres.consts.TMP_CACHE` | ثابت |
| `تيستجريس_كونستس_TMP_DUMP` | `testgres.consts.TMP_DUMP` | ثابت |
| `تيستجريس_كونستس_TMP_NODE` | `testgres.consts.TMP_NODE` | ثابت |
| `تيستجريس_كونستس_TMP_باكوب` | `testgres.consts.TMP_BACKUP` | ثابت |
| `تيستجريس_كونستس_TMP_تيستجريس` | `testgres.consts.TMP_TESTGRES` | ثابت |
| `تيستجريس_كونستس_TMP_تيستجريس_PORTS` | `testgres.consts.TMP_TESTGRES_PORTS` | ثابت |
| `تيستجريس_كونستس_UTILS_LOG_FILE` | `testgres.consts.UTILS_LOG_FILE` | ثابت |
| `تيستجريس_كونستس_WAL_KEEP_SIZE` | `testgres.consts.WAL_KEEP_SIZE` | ثابت |
| `تيستجريس_كونستس_WAL_KEEP_سيجمينتس` | `testgres.consts.WAL_KEEP_SEGMENTS` | ثابت |
| `تيستجريس_كونستس_XLOG_كونترول_FILE` | `testgres.consts.XLOG_CONTROL_FILE` | ثابت |
| `تيستجريس_كونستس_باكوب_LOG_FILE` | `testgres.consts.BACKUP_LOG_FILE` | ثابت |
| `تيستجريس_كونستس_بيناري_NAME_PG_CTL` | `testgres.consts.BINARY_NAME__PG_CTL` | ثابت |
| `تيستجريس_كونستس_بيناري_NAME_بوستجريس` | `testgres.consts.BINARY_NAME__POSTGRES` | ثابت |
| `تيستجريس_كونستس_ريكوفيري_CONF_FILE` | `testgres.consts.RECOVERY_CONF_FILE` | ثابت |
| `تيستجريس_كونستس_لوجيكال_REPL_MAX_كاتشوب_محاولات` | `testgres.consts.LOGICAL_REPL_MAX_CATCHUP_ATTEMPTS` | ثابت |
| `تيستجريس_نود_DATA_DIR` | `testgres.node.DATA_DIR` | ثابت |
| `تيستجريس_نود_HBA_CONF_FILE` | `testgres.node.HBA_CONF_FILE` | ثابت |
| `تيستجريس_نود_LOGS_DIR` | `testgres.node.LOGS_DIR` | ثابت |
| `تيستجريس_نود_MAX_WAL_سينديرس` | `testgres.node.MAX_WAL_SENDERS` | ثابت |
| `تيستجريس_نود_MAX_ريبليكاتيون_SLOTS` | `testgres.node.MAX_REPLICATION_SLOTS` | ثابت |
| `تيستجريس_نود_MAX_لوجيكال_ريبليكاتيون_وركيرس` | `testgres.node.MAX_LOGICAL_REPLICATION_WORKERS` | ثابت |
| `تيستجريس_نود_MAX_وركير_بروسيسيس` | `testgres.node.MAX_WORKER_PROCESSES` | ثابت |
| `تيستجريس_نود_PG_AUTO_CONF_FILE` | `testgres.node.PG_AUTO_CONF_FILE` | ثابت |
| `تيستجريس_نود_PG_CONF_FILE` | `testgres.node.PG_CONF_FILE` | ثابت |
| `تيستجريس_نود_PG_LOG_FILE` | `testgres.node.PG_LOG_FILE` | ثابت |
| `تيستجريس_نود_TMP_DUMP` | `testgres.node.TMP_DUMP` | ثابت |
| `تيستجريس_نود_TMP_NODE` | `testgres.node.TMP_NODE` | ثابت |
| `تيستجريس_نود_UTILS_LOG_FILE` | `testgres.node.UTILS_LOG_FILE` | ثابت |
| `تيستجريس_نود_WAL_KEEP_SIZE` | `testgres.node.WAL_KEEP_SIZE` | ثابت |
| `تيستجريس_نود_WAL_KEEP_سيجمينتس` | `testgres.node.WAL_KEEP_SEGMENTS` | ثابت |
| `تيستجريس_نود_ريكوفيري_CONF_FILE` | `testgres.node.RECOVERY_CONF_FILE` | ثابت |
