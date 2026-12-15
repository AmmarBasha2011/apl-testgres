"""مولّد تلقائياً — مكتبة testgres لـ APL.

مكتبة testgres للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية testgres، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TESTGRES_FUNCS = {
    "تيستجريس_إعداد_اسحب_إعداد": "testgres.config.pop_config",
    "تيستجريس_إعداد_بوش_إعداد": "testgres.config.push_config",
    "تيستجريس_إعداد_جلوبال_إعداد": "testgres.config.GlobalConfig",
    "تيستجريس_إعداد_جلوبال_إعداد_انسخ": "testgres.config.GlobalConfig.copy",
    "تيستجريس_إعداد_جلوبال_إعداد_حدّث": "testgres.config.GlobalConfig.update",
    "تيستجريس_إعداد_جلوبال_إعداد_ضبط_وس_وبس": "testgres.config.GlobalConfig.set_os_ops",
    "تيستجريس_إعداد_جلوبال_إعداد_عناصر": "testgres.config.GlobalConfig.items",
    "تيستجريس_إعداد_جلوبال_إعداد_مفاتيح": "testgres.config.GlobalConfig.keys",
    "تيستجريس_إعداد_سكوبيد_إعداد": "testgres.config.scoped_config",
    "تيستجريس_إعداد_كونفيجور_تيستجريس": "testgres.config.configure_testgres",
    "تيستجريس_ابي_جلب_جديد_نود": "testgres.api.get_new_node",
    "تيستجريس_ابي_جلب_ريموت_نود": "testgres.api.get_remote_node",
    "تيستجريس_باكوب_نود_باكوب": "testgres.backup.NodeBackup",
    "تيستجريس_باكوب_نود_باكوب_سباون_بريماري": "testgres.backup.NodeBackup.spawn_primary",
    "تيستجريس_باكوب_نود_باكوب_سباون_ريبليكا": "testgres.backup.NodeBackup.spawn_replica",
    "تيستجريس_باكوب_نود_باكوب_كلينوب": "testgres.backup.NodeBackup.cleanup",
    "تيستجريس_بوبسوب_بوبليكاتيون": "testgres.pubsub.Publication",
    "تيستجريس_بوبسوب_بوبليكاتيون_أسقط": "testgres.pubsub.Publication.drop",
    "تيستجريس_بوبسوب_بوبليكاتيون_أضف_تابليس": "testgres.pubsub.Publication.add_tables",
    "تيستجريس_بوبسوب_سوبسكريبتيون": "testgres.pubsub.Subscription",
    "تيستجريس_بوبسوب_سوبسكريبتيون_أسقط": "testgres.pubsub.Subscription.drop",
    "تيستجريس_بوبسوب_سوبسكريبتيون_ديسابل": "testgres.pubsub.Subscription.disable",
    "تيستجريس_بوبسوب_سوبسكريبتيون_ريفريش": "testgres.pubsub.Subscription.refresh",
    "تيستجريس_بوبسوب_سوبسكريبتيون_كاتشوب": "testgres.pubsub.Subscription.catchup",
    "تيستجريس_بوبسوب_سوبسكريبتيون_ينابل": "testgres.pubsub.Subscription.enable",
    "تيستجريس_بورت_ماناجير_بورت_ماناجير": "testgres.port_manager.PortManager",
    "تيستجريس_بورت_ماناجير_بورت_ماناجير_ريسيرف_بورت": "testgres.port_manager.PortManager.reserve_port",
    "تيستجريس_بورت_ماناجير_بورت_ماناجير_ريليس_بورت": "testgres.port_manager.PortManager.release_port",
    "تيستجريس_بوستجريس_كونفيجوراتيون_يكسيبتيونس_بوستجريس_إعداد_استثناء": "testgres.postgres_configuration.exceptions.PostgresConfigException",
    "تيستجريس_بوستجريس_كونفيجوراتيون_يكسيبتيونس_بوستجريس_إعداد_استثناء_أساس": "testgres.postgres_configuration.exceptions.PostgresConfigExceptionBase",
    "تيستجريس_بوستجريس_كونفيجوراتيون_يكسيبتيونس_بوستجريس_إعداد_بوج_تشيك_استثناء": "testgres.postgres_configuration.exceptions.PostgresConfigBugCheckException",
    "تيستجريس_ديفاولتس_افتراضي_دبنام": "testgres.defaults.default_dbname",
    "تيستجريس_ديفاولتس_افتراضي_وسيرنام": "testgres.defaults.default_username",
    "تيستجريس_ديفاولتس_افتراضي_وسيرنام_2": "testgres.defaults.default_username2",
    "تيستجريس_ديفاولتس_جينيرات_اب_اسم": "testgres.defaults.generate_app_name",
    "تيستجريس_ديفاولتس_جينيرات_سيستيم_يد": "testgres.defaults.generate_system_id",
    "تيستجريس_ديكوراتورس_بوسيتيونال_ارجس_هاك": "testgres.decorators.positional_args_hack",
    "تيستجريس_ديكوراتورس_ميثود_مزخرف": "testgres.decorators.method_decorator",
    "تيستجريس_ذاكرة_مؤقتة_مخزّن_ينيتدب": "testgres.cache.cached_initdb",
    "تيستجريس_ريس_خطأ_ريس_خطأ": "testgres.raise_error.RaiseError",
    "تيستجريس_ريس_خطأ_ريس_خطأ_بج_كتل_ريتورنس_ا_زيرو_بيد": "testgres.raise_error.RaiseError.pg_ctl_returns_a_zero_pid",
    "تيستجريس_ريس_خطأ_ريس_خطأ_بج_كتل_ريتورنس_ان_ونيكسبيكتيد_نص": "testgres.raise_error.RaiseError.pg_ctl_returns_an_unexpected_string",
    "تيستجريس_ريس_خطأ_ريس_خطأ_بج_كتل_ريتورنس_ان_يمبتي_نص": "testgres.raise_error.RaiseError.pg_ctl_returns_an_empty_string",
    "تيستجريس_ريس_خطأ_ريس_خطأ_فونكتيون_ديد_مولتيبل_محاولات_ويثاوت_ستابل_نتيجة": "testgres.raise_error.RaiseError.function_did_multiple_attempts_without_stable_result",
    "تيستجريس_ريس_خطأ_ريس_خطأ_ميثود_هل_نوت_يمبليمينتيد": "testgres.raise_error.RaiseError.method_is_not_implemented",
    "تيستجريس_ريس_خطأ_ريس_خطأ_نود_ير_كانت_كيل": "testgres.raise_error.RaiseError.node_err__cant_kill",
    "تيستجريس_ريس_خطأ_ريس_خطأ_نود_ير_كانت_ينوميرات_تشيلد_بروسيسيس": "testgres.raise_error.RaiseError.node_err__cant_enumerate_child_processes",
    "تيستجريس_ستاندبي_أول": "testgres.standby.First",
    "تيستجريس_ستاندبي_أي": "testgres.standby.Any",
    "تيستجريس_لوجير_تيستجريس_لوجير": "testgres.logger.TestgresLogger",
    "تيستجريس_لوجير_تيستجريس_لوجير_إيقاف": "testgres.logger.TestgresLogger.stop",
    "تيستجريس_لوجير_تيستجريس_لوجير_شغّل": "testgres.logger.TestgresLogger.run",
    "تيستجريس_نود_اب_نود_اب": "testgres.node_app.NodeApp",
    "تيستجريس_نود_اب_نود_اب_ماك_سيمبل": "testgres.node_app.NodeApp.make_simple",
    "تيستجريس_نود_اب_نود_اب_ماك_يمبتي": "testgres.node_app.NodeApp.make_empty",
    "تيستجريس_نود_بروسيس_بروكسي": "testgres.node.ProcessProxy",
    "تيستجريس_نود_بوستجريس_نود": "testgres.node.PostgresNode",
    "تيستجريس_نود_بوستجريس_نود_ألحق_كونف": "testgres.node.PostgresNode.append_conf",
    "تيستجريس_نود_بوستجريس_نود_إيقاف": "testgres.node.PostgresNode.stop",
    "تيستجريس_نود_بوستجريس_نود_افتراضي_كونف": "testgres.node.PostgresNode.default_conf",
    "تيستجريس_نود_بوستجريس_نود_باكوب": "testgres.node.PostgresNode.backup",
    "تيستجريس_نود_بوستجريس_نود_بج_كتل": "testgres.node.PostgresNode.pg_ctl",
    "تيستجريس_نود_بوستجريس_نود_بجبينتش": "testgres.node.PostgresNode.pgbench",
    "تيستجريس_نود_بوستجريس_نود_بجبينتش_تابل_تشيكسومس": "testgres.node.PostgresNode.pgbench_table_checksums",
    "تيستجريس_نود_بوستجريس_نود_بجبينتش_شغّل": "testgres.node.PostgresNode.pgbench_run",
    "تيستجريس_نود_بوستجريس_نود_بجبينتش_ويث_انتظار": "testgres.node.PostgresNode.pgbench_with_wait",
    "تيستجريس_نود_بوستجريس_نود_بجبينتش_ينيت": "testgres.node.PostgresNode.pgbench_init",
    "تيستجريس_نود_بوستجريس_نود_بدء": "testgres.node.PostgresNode.start",
    "تيستجريس_نود_بوستجريس_نود_بدء_2": "testgres.node.PostgresNode.start2",
    "تيستجريس_نود_بوستجريس_نود_بروموت": "testgres.node.PostgresNode.promote",
    "تيستجريس_نود_بوستجريس_نود_بسقل": "testgres.node.PostgresNode.psql",
    "تيستجريس_نود_بوستجريس_نود_بوبليش": "testgres.node.PostgresNode.publish",
    "تيستجريس_نود_بوستجريس_نود_بول_كويري_ونتيل": "testgres.node.PostgresNode.poll_query_until",
    "تيستجريس_نود_بوستجريس_نود_تابل_تشيكسوم": "testgres.node.PostgresNode.table_checksum",
    "تيستجريس_نود_بوستجريس_نود_جلب_كونترول_بيانات": "testgres.node.PostgresNode.get_control_data",
    "تيستجريس_نود_بوستجريس_نود_ريبليكات": "testgres.node.PostgresNode.replicate",
    "تيستجريس_نود_بوستجريس_نود_ريستارت": "testgres.node.PostgresNode.restart",
    "تيستجريس_نود_بوستجريس_نود_ريستور": "testgres.node.PostgresNode.restore",
    "تيستجريس_نود_بوستجريس_نود_ريلود": "testgres.node.PostgresNode.reload",
    "تيستجريس_نود_بوستجريس_نود_ريليس_ريساورسيس": "testgres.node.PostgresNode.release_resources",
    "تيستجريس_نود_بوستجريس_نود_ساف_بسقل": "testgres.node.PostgresNode.safe_psql",
    "تيستجريس_نود_بوستجريس_نود_ستاتوس": "testgres.node.PostgresNode.status",
    "تيستجريس_نود_بوستجريس_نود_سجل_ريدير": "testgres.node.PostgresNodeLogReader",
    "تيستجريس_نود_بوستجريس_نود_سجل_ريدير_اقرأ": "testgres.node.PostgresNodeLogReader.read",
    "تيستجريس_نود_بوستجريس_نود_سلو_بدء": "testgres.node.PostgresNode.slow_start",
    "تيستجريس_نود_بوستجريس_نود_سوبسكريب": "testgres.node.PostgresNode.subscribe",
    "تيستجريس_نود_بوستجريس_نود_ضبط_اوتو_كونف": "testgres.node.PostgresNode.set_auto_conf",
    "تيستجريس_نود_بوستجريس_نود_ضبط_سينتشروناوس_ستاندبيس": "testgres.node.PostgresNode.set_synchronous_standbys",
    "تيستجريس_نود_بوستجريس_نود_فري_بورت": "testgres.node.PostgresNode.free_port",
    "تيستجريس_نود_بوستجريس_نود_فرّغ": "testgres.node.PostgresNode.dump",
    "تيستجريس_نود_بوستجريس_نود_كاتشوب": "testgres.node.PostgresNode.catchup",
    "تيستجريس_نود_بوستجريس_نود_كلون_ويث_جديد_اسم_اند_أساس_دير": "testgres.node.PostgresNode.clone_with_new_name_and_base_dir",
    "تيستجريس_نود_بوستجريس_نود_كلينوب": "testgres.node.PostgresNode.cleanup",
    "تيستجريس_نود_بوستجريس_نود_كونيكت": "testgres.node.PostgresNode.connect",
    "تيستجريس_نود_بوستجريس_نود_كيل": "testgres.node.PostgresNode.kill",
    "تيستجريس_نود_بوستجريس_نود_وبجراد_فروم": "testgres.node.PostgresNode.upgrade_from",
    "تيستجريس_نود_بوستجريس_نود_وتيلس": "testgres.node.PostgresNodeUtils",
    "تيستجريس_نود_بوستجريس_نود_وتيلس_ديتيكت_بورت_كونفليكت": "testgres.node.PostgresNodeUtils.detect_port_conflict",
    "تيستجريس_نود_بوستجريس_نود_يكسيكوت": "testgres.node.PostgresNode.execute",
    "تيستجريس_نود_بوستجريس_نود_ينيت": "testgres.node.PostgresNode.init",
    "تيستجريس_نود_حالة_بوستجريس_نود_حالة": "testgres.node_state.PostgresNodeState",
    "تيستجريس_وتيلس_بارس_بج_فيرسيون": "testgres.utils.parse_pg_version",
    "تيستجريس_وتيلس_بج_فير": "testgres.utils.PgVer",
    "تيستجريس_وتيلس_جلب_بج_إعداد": "testgres.utils.get_pg_config",
    "تيستجريس_وتيلس_جلب_بج_إعداد_2": "testgres.utils.get_pg_config2",
    "تيستجريس_وتيلس_جلب_بج_فيرسيون": "testgres.utils.get_pg_version",
    "تيستجريس_وتيلس_جلب_بج_فيرسيون_2": "testgres.utils.get_pg_version2",
    "تيستجريس_وتيلس_جلب_بج_نود_حالة": "testgres.utils.get_pg_node_state",
    "تيستجريس_وتيلس_جلب_بين_دير": "testgres.utils.get_bin_dir",
    "تيستجريس_وتيلس_جلب_بين_مسار": "testgres.utils.get_bin_path",
    "تيستجريس_وتيلس_جلب_بين_مسار_2": "testgres.utils.get_bin_path2",
    "تيستجريس_وتيلس_خيارات_نص": "testgres.utils.options_string",
    "تيستجريس_وتيلس_كلين_عند_خطأ": "testgres.utils.clean_on_error",
    "تيستجريس_وتيلس_ملف_ذيل": "testgres.utils.file_tail",
    "تيستجريس_وتيلس_يبرينت": "testgres.utils.eprint",
    "تيستجريس_وتيلس_يكسيكوت_وتيليتي": "testgres.utils.execute_utility",
    "تيستجريس_وتيلس_يكسيكوت_وتيليتي_2": "testgres.utils.execute_utility2",
    "تيستجريس_وتيلس_يكسيكوت_وتيليتي_3": "testgres.utils.execute_utility3",
    "تيستجريس_وتيلس_ينتيرنال_ريسيرف_بورت": "testgres.utils.internal__reserve_port",
    "تيستجريس_وتيلس_ينتيرنال_ريليس_بورت": "testgres.utils.internal__release_port",
    "تيستجريس_يكسيبتيونس_إيقاف_نود_استثناء": "testgres.exceptions.StopNodeException",
    "تيستجريس_يكسيبتيونس_باكوب_استثناء": "testgres.exceptions.BackupException",
    "تيستجريس_يكسيبتيونس_بدء_نود_استثناء": "testgres.exceptions.StartNodeException",
    "تيستجريس_يكسيبتيونس_بورت_فور_استثناء": "testgres.exceptions.PortForException",
    "تيستجريس_يكسيبتيونس_كاتش_وب_استثناء": "testgres.exceptions.CatchUpException",
    "تيستجريس_يكسيبتيونس_كويري_استثناء": "testgres.exceptions.QueryException",
    "تيستجريس_يكسيبتيونس_كويري_مهلة_استثناء": "testgres.exceptions.QueryTimeoutException",
    "تيستجريس_يكسيبتيونس_نود_استثناء": "testgres.exceptions.NodeException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_اري_كونتينت_نوت_سوبورتيد_استثناء": "testgres.exceptions.NodeConnectionArrayContentNotSupportedException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_استثناء": "testgres.exceptions.NodeConnectionException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_بروجرامينج_استثناء": "testgres.exceptions.NodeConnectionProgrammingException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_بيانات_استثناء": "testgres.exceptions.NodeConnectionDataException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_ترانساكتيون_رولباك_استثناء": "testgres.exceptions.NodeConnectionTransactionRollbackException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_داتاباس_استثناء": "testgres.exceptions.NodeConnectionDatabaseException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_كويري_كانسيليد_استثناء": "testgres.exceptions.NodeConnectionQueryCanceledException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_نوت_سوبورتيد_استثناء": "testgres.exceptions.NodeConnectionNotSupportedException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_وبيراتيونال_استثناء": "testgres.exceptions.NodeConnectionOperationalException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_ينتيجريتي_استثناء": "testgres.exceptions.NodeConnectionIntegrityException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_ينتيرفاك_استثناء": "testgres.exceptions.NodeConnectionInterfaceException",
    "تيستجريس_يكسيبتيونس_نود_كونيكتيون_ينتيرنال_استثناء": "testgres.exceptions.NodeConnectionInternalException",
    "تيستجريس_يكسيبتيونس_ينيت_نود_استثناء": "testgres.exceptions.InitNodeException",
    "تيستجريس_ينومس_X_سجل_ميثود": "testgres.enums.XLogMethod",
    "تيستجريس_ينومس_بروسيس_نوع": "testgres.enums.ProcessType",
    "تيستجريس_ينومس_بروسيس_نوع_فروم_بروسيس": "testgres.enums.ProcessType.from_process",
    "تيستجريس_ينومس_فرّغ_فورمات": "testgres.enums.DumpFormat",
    "تيستجريس_ينومس_نود_ستاتوس": "testgres.enums.NodeStatus",
    "تيستجريس_ينومس_يسولاتيون_ليفيل": "testgres.enums.IsolationLevel",
}

TESTGRES_CONSTS = {
    "تيستجريس_إعداد_TMP_CACHE": "testgres.config.TMP_CACHE",
    "تيستجريس_باكوب_DATA_DIR": "testgres.backup.DATA_DIR",
    "تيستجريس_باكوب_PG_CONF_FILE": "testgres.backup.PG_CONF_FILE",
    "تيستجريس_باكوب_TMP_NODE": "testgres.backup.TMP_NODE",
    "تيستجريس_باكوب_TMP_باكوب": "testgres.backup.TMP_BACKUP",
    "تيستجريس_باكوب_باكوب_LOG_FILE": "testgres.backup.BACKUP_LOG_FILE",
    "تيستجريس_بوبسوب_لوجيكال_REPL_MAX_كاتشوب_محاولات": "testgres.pubsub.LOGICAL_REPL_MAX_CATCHUP_ATTEMPTS",
    "تيستجريس_ذاكرة_مؤقتة_XLOG_كونترول_FILE": "testgres.cache.XLOG_CONTROL_FILE",
    "تيستجريس_كونستس_DATA_DIR": "testgres.consts.DATA_DIR",
    "تيستجريس_كونستس_HBA_CONF_FILE": "testgres.consts.HBA_CONF_FILE",
    "تيستجريس_كونستس_LOGS_DIR": "testgres.consts.LOGS_DIR",
    "تيستجريس_كونستس_MAX_WAL_سينديرس": "testgres.consts.MAX_WAL_SENDERS",
    "تيستجريس_كونستس_MAX_ريبليكاتيون_SLOTS": "testgres.consts.MAX_REPLICATION_SLOTS",
    "تيستجريس_كونستس_MAX_لوجيكال_ريبليكاتيون_وركيرس": "testgres.consts.MAX_LOGICAL_REPLICATION_WORKERS",
    "تيستجريس_كونستس_MAX_وركير_بروسيسيس": "testgres.consts.MAX_WORKER_PROCESSES",
    "تيستجريس_كونستس_PG_AUTO_CONF_FILE": "testgres.consts.PG_AUTO_CONF_FILE",
    "تيستجريس_كونستس_PG_CONF_FILE": "testgres.consts.PG_CONF_FILE",
    "تيستجريس_كونستس_PG_CTL_ستاتوس_BAD_داتادير": "testgres.consts.PG_CTL__STATUS__BAD_DATADIR",
    "تيستجريس_كونستس_PG_CTL_ستاتوس_NODE_IS_ستوبيد": "testgres.consts.PG_CTL__STATUS__NODE_IS_STOPPED",
    "تيستجريس_كونستس_PG_CTL_ستاتوس_OK": "testgres.consts.PG_CTL__STATUS__OK",
    "تيستجريس_كونستس_PG_CTL_ستاتوس_فيليد": "testgres.consts.PG_CTL__STATUS__FAILED",
    "تيستجريس_كونستس_PG_LOG_FILE": "testgres.consts.PG_LOG_FILE",
    "تيستجريس_كونستس_PG_PID_FILE": "testgres.consts.PG_PID_FILE",
    "تيستجريس_كونستس_TMP_CACHE": "testgres.consts.TMP_CACHE",
    "تيستجريس_كونستس_TMP_DUMP": "testgres.consts.TMP_DUMP",
    "تيستجريس_كونستس_TMP_NODE": "testgres.consts.TMP_NODE",
    "تيستجريس_كونستس_TMP_باكوب": "testgres.consts.TMP_BACKUP",
    "تيستجريس_كونستس_TMP_تيستجريس": "testgres.consts.TMP_TESTGRES",
    "تيستجريس_كونستس_TMP_تيستجريس_PORTS": "testgres.consts.TMP_TESTGRES_PORTS",
    "تيستجريس_كونستس_UTILS_LOG_FILE": "testgres.consts.UTILS_LOG_FILE",
    "تيستجريس_كونستس_WAL_KEEP_SIZE": "testgres.consts.WAL_KEEP_SIZE",
    "تيستجريس_كونستس_WAL_KEEP_سيجمينتس": "testgres.consts.WAL_KEEP_SEGMENTS",
    "تيستجريس_كونستس_XLOG_كونترول_FILE": "testgres.consts.XLOG_CONTROL_FILE",
    "تيستجريس_كونستس_باكوب_LOG_FILE": "testgres.consts.BACKUP_LOG_FILE",
    "تيستجريس_كونستس_بيناري_NAME_PG_CTL": "testgres.consts.BINARY_NAME__PG_CTL",
    "تيستجريس_كونستس_بيناري_NAME_بوستجريس": "testgres.consts.BINARY_NAME__POSTGRES",
    "تيستجريس_كونستس_ريكوفيري_CONF_FILE": "testgres.consts.RECOVERY_CONF_FILE",
    "تيستجريس_كونستس_لوجيكال_REPL_MAX_كاتشوب_محاولات": "testgres.consts.LOGICAL_REPL_MAX_CATCHUP_ATTEMPTS",
    "تيستجريس_نود_DATA_DIR": "testgres.node.DATA_DIR",
    "تيستجريس_نود_HBA_CONF_FILE": "testgres.node.HBA_CONF_FILE",
    "تيستجريس_نود_LOGS_DIR": "testgres.node.LOGS_DIR",
    "تيستجريس_نود_MAX_WAL_سينديرس": "testgres.node.MAX_WAL_SENDERS",
    "تيستجريس_نود_MAX_ريبليكاتيون_SLOTS": "testgres.node.MAX_REPLICATION_SLOTS",
    "تيستجريس_نود_MAX_لوجيكال_ريبليكاتيون_وركيرس": "testgres.node.MAX_LOGICAL_REPLICATION_WORKERS",
    "تيستجريس_نود_MAX_وركير_بروسيسيس": "testgres.node.MAX_WORKER_PROCESSES",
    "تيستجريس_نود_PG_AUTO_CONF_FILE": "testgres.node.PG_AUTO_CONF_FILE",
    "تيستجريس_نود_PG_CONF_FILE": "testgres.node.PG_CONF_FILE",
    "تيستجريس_نود_PG_LOG_FILE": "testgres.node.PG_LOG_FILE",
    "تيستجريس_نود_TMP_DUMP": "testgres.node.TMP_DUMP",
    "تيستجريس_نود_TMP_NODE": "testgres.node.TMP_NODE",
    "تيستجريس_نود_UTILS_LOG_FILE": "testgres.node.UTILS_LOG_FILE",
    "تيستجريس_نود_WAL_KEEP_SIZE": "testgres.node.WAL_KEEP_SIZE",
    "تيستجريس_نود_WAL_KEEP_سيجمينتس": "testgres.node.WAL_KEEP_SEGMENTS",
    "تيستجريس_نود_ريكوفيري_CONF_FILE": "testgres.node.RECOVERY_CONF_FILE",
}

IMPORT_MODULES = ['testgres', 'testgres.api', 'testgres.backup', 'testgres.cache', 'testgres.config', 'testgres.consts', 'testgres.decorators', 'testgres.defaults', 'testgres.enums', 'testgres.exceptions', 'testgres.logger', 'testgres.node', 'testgres.node_app', 'testgres.node_state', 'testgres.port_manager', 'testgres.postgres_configuration.exceptions', 'testgres.pubsub', 'testgres.raise_error', 'testgres.standby', 'testgres.utils']
IMPORT_CHECK = r"(?<![\w.])(?:testgres)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TESTGRES_HELP = [
    "# testgres - مكتبة testgres للغة APL",
]

_TESTGRES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _testgres_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TESTGRES_CONSTS:
        return TESTGRES_CONSTS[word]
    if word in TESTGRES_FUNCS:
        return TESTGRES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TESTGRES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TESTGRES_TOKEN.sub(_testgres_replace, text)
